#!/usr/bin/env python3
"""Generate the complete current structural reference without music execution.

Readable guides cover roots, definitions, property records and maps. An exact
local-keyword register covers every schema node, including branches, items and
boolean schemas. Child links preserve composition without copying ancestor trees.
This is documentation generation, not a semantic validator or converter test.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urldefrag, urljoin

ROOT = Path(__file__).resolve().parents[1]
CURRENT = ['ostf-5.4.0.schema.json', 'ostf-production-session-0.7.schema.json', 'ostf-distributed-session-0.7.schema.json', 'ostf-package-manifest-1.4.schema.json', 'ostf-plugin-context-1.4.schema.json', 'ostf-common-1.0.schema.json', 'ostf-musical-model-1.0.schema.json', 'ostf-notation-1.0.schema.json', 'ostf-interchange-1.0.schema.json', 'ostf-audio-model-1.0.schema.json', 'ostf-special-tracks-1.0.schema.json', 'ostf-generative-music-1.1.schema.json', 'ostf-generation-exchange-1.1.schema.json', 'ostf-musical-expression-1.0.schema.json', 'ostf-portable-dsp-1.0.schema.json', 'ostf-reproducibility-1.0.schema.json', 'ostf-implementation-profile-1.0.schema.json', 'ostf-lite-1.0.schema.json', 'ostf-efficient-exchange-1.0.schema.json']
SEMANTICS = {'ostf-5.4.0.schema.json': [('Current specification', 'SPECIFICATION.md'), ('Inherited normative foundation', 'COMPLETE_MANUAL.md#baseline-5-3')], 'ostf-production-session-0.7.schema.json': [('Current specification', 'SPECIFICATION.md'), ('Inherited normative foundation', 'COMPLETE_MANUAL.md#baseline-5-3')], 'ostf-distributed-session-0.7.schema.json': [('Current specification', 'SPECIFICATION.md'), ('Inherited normative foundation', 'COMPLETE_MANUAL.md#baseline-5-3')], 'ostf-package-manifest-1.4.schema.json': [('Normative semantics', 'PACKAGE_AND_MIGRATION.md'), ('Current specification', 'SPECIFICATION.md')], 'ostf-plugin-context-1.4.schema.json': [('Current specification', 'SPECIFICATION.md'), ('Inherited normative foundation', 'COMPLETE_MANUAL.md#baseline-5-3')], 'ostf-common-1.0.schema.json': [('Current specification', 'SPECIFICATION.md'), ('Inherited normative foundation', 'COMPLETE_MANUAL.md#baseline-5-3')], 'ostf-musical-model-1.0.schema.json': [('Musical Model', 'COMPLETE_MANUAL.md#source-docs-musical-model-md')], 'ostf-notation-1.0.schema.json': [('Notation', 'COMPLETE_MANUAL.md#source-docs-notation-md')], 'ostf-interchange-1.0.schema.json': [('Interchange', 'COMPLETE_MANUAL.md#source-docs-interchange-md')], 'ostf-audio-model-1.0.schema.json': [('Audio Model', 'COMPLETE_MANUAL.md#source-docs-audio-model-md')], 'ostf-special-tracks-1.0.schema.json': [('Special Tracks', 'COMPLETE_MANUAL.md#source-docs-special-tracks-md')], 'ostf-generative-music-1.1.schema.json': [('Normative semantics', 'GENERATION_INTEGRATION.md'), ('Current specification', 'SPECIFICATION.md')], 'ostf-generation-exchange-1.1.schema.json': [('Normative semantics', 'GENERATION_INTEGRATION.md'), ('Current specification', 'SPECIFICATION.md')], 'ostf-musical-expression-1.0.schema.json': [('Normative semantics', 'MUSICAL_EXPRESSION.md'), ('Current specification', 'SPECIFICATION.md')], 'ostf-portable-dsp-1.0.schema.json': [('Normative semantics', 'PORTABLE_DSP.md'), ('Current specification', 'SPECIFICATION.md')], 'ostf-reproducibility-1.0.schema.json': [('Normative semantics', 'REPRODUCIBILITY.md'), ('Current specification', 'SPECIFICATION.md')], 'ostf-implementation-profile-1.0.schema.json': [('Normative semantics', 'IMPLEMENTATION_PROFILES.md'), ('Current specification', 'SPECIFICATION.md')], 'ostf-lite-1.0.schema.json': [('Normative semantics', 'OSTF_LITE.md'), ('Current specification', 'SPECIFICATION.md')], 'ostf-efficient-exchange-1.0.schema.json': [('Normative semantics', 'EFFICIENT_EXCHANGE.md'), ('Current specification', 'SPECIFICATION.md')]}

# Annotation/default/example objects are literal values, not schema declarations.
SCHEMA_MAPS = {"$defs", "definitions", "properties", "patternProperties", "dependentSchemas"}
SCHEMA_SINGLES = {
    "additionalProperties", "additionalItems", "items", "contains", "propertyNames",
    "unevaluatedProperties", "unevaluatedItems", "contentSchema", "if", "then", "else", "not",
}
SCHEMA_ARRAYS = {"allOf", "anyOf", "oneOf", "prefixItems"}
SCHEMA_CHILDREN = SCHEMA_MAPS | SCHEMA_SINGLES | SCHEMA_ARRAYS

GLOSSARY = {
    "$schema": "Declares the JSON Schema dialect. It is schema metadata, not an OSTF instance field.",
    "$id": "Identifies the schema resource and establishes the reference base. Logical schema URLs do not require a network fetch.",
    "$ref": "Apply the referenced schema at the same instance location. In this dialect, sibling constraints also apply.",
    "$defs": "Named reusable schemas. A definition applies when referenced or otherwise applied; its mere presence does not require an instance field.",
    "definitions": "Legacy container for named reusable schemas; child schemas and references are preserved explicitly.",
    "$anchor": "Names a schema location for fragment reference resolution.",
    "$dynamicAnchor": "Names a dynamic-reference location under the declared dialect.",
    "$dynamicRef": "A dynamic reference whose target follows the dialect's dynamic-scope rules.",
    "$vocabulary": "Declares schema vocabularies and whether a validator must support them.",
    "$comment": "A schema-author comment, not instance data or an executable instruction.",
    "title": "A human-readable schema title; it does not identify a musical entity.",
    "description": "Schema-authored explanatory text. Exact text is retained in the register; cross-object normative prose still governs semantics.",
    "type": "Allowed JSON type or types. An integer has no fractional component; no string-to-number coercion is implied.",
    "const": "The value must equal the stated JSON value exactly, including its JSON type.",
    "enum": "The value must equal one of the listed JSON values.",
    "properties": "Schemas for named object members. Listing a member does not make it required; requiredness is separate.",
    "required": "For an object, all listed members must be present, even when absent from this branch's properties table. Null is a value, not absence.",
    "additionalProperties": "Apply the child schema to members not covered by this schema object's properties or patternProperties. False forbids them; true permits them. The scope is local to this schema object.",
    "propertyNames": "Every object key, treated as a string, must satisfy the child schema. This constrains keys, not values.",
    "patternProperties": "Apply child schemas to values whose keys match their regular expressions. Multiple matching patterns all apply.",
    "minProperties": "Minimum number of object members, including members accepted by a map schema.",
    "maxProperties": "Maximum number of object members.",
    "dependentRequired": "When a trigger property is present, all associated properties must also be present. An absent trigger does not activate the dependency.",
    "dependentSchemas": "When a trigger property is present, apply its child schema to the entire object.",
    "items": "Per-item schema in the scope defined by the dialect. In the bundled homogeneous arrays it constrains array entries; array length is separate.",
    "prefixItems": "Apply the indexed child schemas to the corresponding initial array positions.",
    "additionalItems": "Preserved legacy tuple-array keyword; interpretation follows the declared dialect.",
    "minItems": "Minimum number of array entries.",
    "maxItems": "Maximum number of array entries.",
    "uniqueItems": "When true, entries must be distinct by JSON value. This alone does not ensure different objects have distinct id fields.",
    "contains": "At least the required number of array entries must match the child schema. The default minimum count is one unless minContains says otherwise; items constraints still apply.",
    "minContains": "Minimum number of entries matching contains; has no effect without contains.",
    "maxContains": "Maximum number of entries matching contains; has no effect without contains.",
    "minLength": "Minimum string length in Unicode code points, not bytes or displayed graphemes.",
    "maxLength": "Maximum string length in Unicode code points.",
    "pattern": "A regular-expression match is required. Search matching is used unless the expression anchors itself; exact escaping is retained.",
    "format": "Named format annotation or assertion under the validator's declared configuration. Enable and disclose required format checking; no URI fetch or content execution is implied.",
    "minimum": "Inclusive numeric lower bound.",
    "maximum": "Inclusive numeric upper bound.",
    "exclusiveMinimum": "Strict numeric lower bound; equality is excluded.",
    "exclusiveMaximum": "Strict numeric upper bound; equality is excluded.",
    "multipleOf": "The numeric value must be an exact multiple of the stated positive number.",
    "allOf": "Every indexed child schema must match; this is conjunction, not a choice.",
    "anyOf": "At least one indexed child schema must match; several may match.",
    "oneOf": "Exactly one indexed child schema must match; zero and multiple matches both fail.",
    "not": "The child schema must not match. For an object, not with required:[x] forbids member x.",
    "if": "Test the child schema without making a non-match an error by itself. Then applies on a match and else on a non-match. A properties-only test does not require a member to exist.",
    "then": "Apply this child schema only when the sibling if matches.",
    "else": "Apply this child schema only when the sibling if does not match.",
    "unevaluatedProperties": "Apply the child schema to object members not evaluated by applicable schema rules, following the dialect's evaluation semantics.",
    "unevaluatedItems": "Apply the child schema to array entries not evaluated by applicable schema rules.",
    "default": "A default annotation, not an instruction to insert a value or rewrite an omitted field. OSTF's explicit omission semantics remain authoritative.",
    "examples": "Illustrative annotations, not value restrictions or execution evidence.",
    "deprecated": "An annotation discouraging future use; it does not invalidate a value by itself.",
    "readOnly": "An intended-access annotation; it does not authenticate a caller or enforce permissions.",
    "writeOnly": "An intended-access annotation; it does not encrypt or hide data.",
    "contentEncoding": "An embedded-content encoding annotation; decoding or execution is not implied.",
    "contentMediaType": "An annotation describing embedded content's media type.",
    "contentSchema": "A schema for embedded content under the declared content vocabulary.",
}


def pointer_token(value):
    return str(value).replace("~", "~0").replace("/", "~1")


def schema_children(schema, path):
    if not isinstance(schema, dict):
        return []
    result = []
    for keyword, value in schema.items():
        prefix = path + "/" + pointer_token(keyword)
        if keyword in SCHEMA_MAPS and isinstance(value, dict):
            for key, child in value.items():
                if isinstance(child, (dict, bool)):
                    result.append((keyword, str(key), prefix + "/" + pointer_token(key), child))
        elif keyword in SCHEMA_SINGLES and isinstance(value, (dict, bool)):
            result.append((keyword, None, prefix, value))
        elif (keyword in SCHEMA_ARRAYS or keyword == "items") and isinstance(value, list):
            for index, child in enumerate(value):
                if isinstance(child, (dict, bool)):
                    result.append((keyword, str(index), prefix + "/" + str(index), child))
    return result


def walk_schema(schema, path="#"):
    yield path, schema
    for _, _, child_path, child in schema_children(schema, path):
        yield from walk_schema(child, child_path)


def is_named_definition(path):
    parts = path.split("/")
    return len(parts) >= 3 and parts[-2] in ("$defs", "definitions")


def has_guide(path, schema):
    return path == "#" or is_named_definition(path) or (
        isinstance(schema, dict) and any(key in schema for key in ("properties", "propertyNames", "patternProperties"))
    )


def anchor(filename, path, prefix="node"):
    return prefix + "-" + hashlib.sha256((filename + "\n" + path).encode("utf-8")).hexdigest()[:20]


def cell(value):
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def code(value):
    value = str(value)
    fence = "`" * (max([len(part) for part in re.findall(r"`+", value)] or [0]) + 1)
    return fence + " " + cell(value) + " " + fence


def exact(value):
    return code(json.dumps(value, ensure_ascii=False, separators=(",", ":")))


def ref_link(filename, path, nodes, label=None, guide=True):
    use_guide = guide and has_guide(path, nodes[filename][path])
    label = cell(path if label is None else label).replace("[", "\\[").replace("]", "\\]").replace("`", "\\`")
    return "[" + label + "](#" + anchor(filename, path, "guide" if use_guide else "node") + ")"


def meaning_links(filename):
    return "; ".join("[" + label + "](" + target + ")" for label, target in SEMANTICS[filename])


def resolve_ref(filename, ref, schemas, by_id, nodes):
    absolute, fragment = urldefrag(urljoin(schemas[filename]["$id"], ref))
    target_file = by_id.get(absolute)
    target_path = "#" + unquote(fragment)
    if target_file is None or target_path not in nodes[target_file]:
        return None
    return target_file, target_path


def type_summary(schema, filename, schemas, by_id, nodes):
    if isinstance(schema, bool):
        return "any JSON value" if schema else "no JSON value"
    if "$ref" in schema:
        target = resolve_ref(filename, schema["$ref"], schemas, by_id, nodes)
        if target:
            label = schema["$ref"] if target[0] != filename else target[1].rsplit("/", 1)[-1]
            return ref_link(*target, nodes, label=label)
        return code(schema["$ref"])
    if "const" in schema:
        return "exactly " + exact(schema["const"])
    if "enum" in schema:
        return "one value of " + exact(schema["enum"])
    typ = schema.get("type")
    if typ == "array":
        child = schema.get("items")
        return "array of " + type_summary(child, filename, schemas, by_id, nodes) if isinstance(child, (dict, bool)) else "array"
    if typ:
        return code(typ) if isinstance(typ, str) else "types " + exact(typ)
    labels = {"oneOf": "exactly one variant", "anyOf": "one or more matching variants", "allOf": "combined constraints", "not": "exclusion"}
    return "; ".join(label for key, label in labels.items() if key in schema) or "schema composition / unconstrained JSON type"


def field_meaning(schema, filename, schemas, by_id, nodes):
    if isinstance(schema, bool):
        return ("This location accepts any JSON value.", "boolean") if schema else ("No JSON value is valid at this location.", "boolean")
    if schema.get("description"):
        return schema["description"], "local-description"
    if "$ref" in schema:
        target = resolve_ref(filename, schema["$ref"], schemas, by_id, nodes)
        if target:
            definition = nodes[target[0]][target[1]]
            if isinstance(definition, dict) and definition.get("description"):
                return definition["description"], "referenced-description"
            return "Value governed by the linked " + target[1].rsplit("/", 1)[-1] + " definition; exact bounds, alternatives and exclusions are documented there.", "reference-structure"
    if "const" in schema:
        return "The exact stored value is " + json.dumps(schema["const"], ensure_ascii=False) + "; this branch accepts no other value.", "structural-explanation"
    if "enum" in schema:
        return "An authored choice from the complete listed value set. The enclosing definition and normative semantics explain each choice's behavior.", "structural-explanation"
    typ = schema.get("type")
    if typ == "array":
        return "An ordered collection. Its item schema, length limits and uniqueness rules are linked; musical effects of order follow the enclosing normative contract.", "structural-explanation"
    if typ == "object":
        return "A structured object. Named members, requiredness, accepted map keys and additional-member rules are documented at this location.", "structural-explanation"
    if typ == "boolean":
        return "An explicit true/false value. Omission is distinct unless the enclosing OSTF contract defines an omission rule.", "structural-explanation"
    if typ in ("integer", "number"):
        return "A numeric value" + (" with no fractional component" if typ == "integer" else "") + ". Exact bounds are listed; units and authority follow the enclosing normative contract.", "structural-explanation"
    if typ == "string":
        return "A text value. Length, pattern and format constraints are listed; labels do not imply identifier equality or executable behavior.", "structural-explanation"
    return "A value constrained by the linked alternatives or combined schemas. Required and forbidden combinations are retained in the exact register.", "structural-explanation"


def compact_conditions(schema):
    if isinstance(schema, bool):
        return "accepts any value" if schema else "rejects every value"
    parts = []
    for key in ("type", "const", "enum", "required", "dependentRequired", "minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum", "minLength", "maxLength", "pattern", "format", "minProperties", "maxProperties", "minItems", "maxItems", "uniqueItems", "minContains", "maxContains", "default"):
        if key in schema:
            parts.append(code(key) + " = " + exact(schema[key]))
    if "$ref" in schema:
        parts.append("applies " + code(schema["$ref"]))
    for key, value in schema.get("properties", {}).items():
        if isinstance(value, dict) and "const" in value:
            parts.append("if present, " + code(key) + " = " + exact(value["const"]))
        elif isinstance(value, dict) and "enum" in value:
            parts.append("if present, " + code(key) + " in " + exact(value["enum"]))
    if "not" in schema:
        excluded = schema["not"]
        if isinstance(excluded, dict) and set(excluded) == {"required"}:
            parts.append("forbids simultaneous presence of " + exact(excluded["required"]))
        else:
            parts.append("includes a linked exclusion")
    if any(key in schema for key in ("if", "then", "else", "allOf", "oneOf", "anyOf")):
        parts.append("includes linked conditional/composition branches")
    return "; ".join(parts) or "no scalar assertion here; linked child schemas and annotations remain applicable"


def local_values(schema):
    if isinstance(schema, bool):
        return schema
    # An empty map/branch container has no child link to record its presence.
    # Retain it literally; nonempty containers are fully described by links.
    return {key: value for key, value in schema.items() if key not in SCHEMA_CHILDREN or (key in SCHEMA_MAPS | SCHEMA_ARRAYS and not value)}


def build():
    raw = {name: (ROOT / "schema" / name).read_bytes() for name in CURRENT}
    schemas = {name: json.loads(value) for name, value in raw.items()}
    nodes = {name: dict(walk_schema(schema)) for name, schema in schemas.items()}
    by_id = {schema["$id"]: name for name, schema in schemas.items()}
    if len(by_id) != len(schemas):
        raise ValueError("Current schema resource IDs must be unique")
    all_keywords = Counter(key for table in nodes.values() for node in table.values() if isinstance(node, dict) for key in node)
    unknown_keywords = sorted(set(all_keywords) - set(GLOSSARY))
    if unknown_keywords:
        raise ValueError("Add precise glossary explanations for schema keywords: " + ", ".join(unknown_keywords))
    all_anchors = [anchor(name, path) for name, table in nodes.items() for path in table]
    if len(set(all_anchors)) != len(all_anchors):
        raise ValueError("Schema-pointer anchor collision")
    lines = [
        "# OSTF 5.4 complete structural reference", "",
        "This generated reference covers the **nineteen current schemas**, including inherited current declarations, all named definitions, primitive types, maps, unions, conditional branches, array item schemas and boolean schemas. It contains a readable guide and an exact schema-node register. The register retains every local keyword value and links every child-schema relationship; abbreviated examples never replace actual constraints.", "",
        "This is a complete **structural** reference. JSON Schema does not express every musical rule. Identity resolution, timing containment, authority, revision handling, editing, rendering and truthful conversion claims also require the [current specification](SPECIFICATION.md), [complete normative manual](COMPLETE_MANUAL.md), [Japanese implementation manual](COMPLETE_MANUAL.ja.md), and profile texts. [Worked examples](EXAMPLES_GUIDE.md) demonstrate selected cases, not every legal combination.", "",
        "## Reading this reference", "",
        "1. Choose a schema in the family index and a record in its named-definition index.",
        "2. Read its field table and immediate required/dependency rules. A branch can require a member without repeating it in that branch's properties table.",
        "3. Follow branch, map-key, map-value and array-item links for exact constraints. `oneOf`, `anyOf` and `allOf` have different meanings.",
        "4. Use the exact node register to reproduce a constraint or annotation. Every schema file and JSON Pointer has a stable anchor; the coverage JSON records each anchor and property declaration.", "",
        "**Required here** applies only to that immediate schema record. All applicable referenced schemas, parent compositions and conditional branches still apply. Omitted values remain omitted unless an OSTF editing operation explicitly writes them. `default` is an annotation, not an insertion command. Format checking must be configured and disclosed by the implementation.", "",
        "When a schema supplies no field-specific prose, the table gives its structural meaning, target definition and normative family references. It does not invent musical units or field authority. Historical version labels in inherited annotations are provenance; current family discriminators and current normative amendments govern this release.", "",
        "## Schema keyword glossary", "",
        "Boolean schema `true` accepts any value at that location; `false` accepts none. A JSON Pointer here identifies a schema location, not automatically an instance-data path. In a pointer, `~1` represents `/` and `~0` represents `~`.", "",
        "| Keyword present in these schemas | Interpretation |", "|---|---|",
    ]
    for keyword in sorted(all_keywords):
        lines.append("| " + code(keyword) + " | " + cell(GLOSSARY[keyword]) + " |")
    lines += ["", "## Current schema families", "", "| Schema | Named definitions including nested definitions | Explicit property declarations | Schema nodes | Normative semantics |", "|---|---:|---:|---:|---|"]
    for name, table in nodes.items():
        definition_count = sum(is_named_definition(path) for path in table)
        property_count = sum(len(node.get("properties", {})) for node in table.values() if isinstance(node, dict))
        lines.append("| [" + name + "](#" + anchor(name, "#", "family") + ") | " + str(definition_count) + " | " + str(property_count) + " | " + str(len(table)) + " | " + meaning_links(name) + " |")
    lines += ["", "Counts include inherited and conditional repetitions, not distinct musical capabilities. Named definitions include nested `legacy33.$defs`; the coverage report also records top-level counts separately.", ""]
    summaries = []
    unresolved_refs = []
    meaning_counts = Counter()
    for name, schema in schemas.items():
        table = nodes[name]
        guides = [(path, node) for path, node in table.items() if has_guide(path, node)]
        definitions = [(path, node) for path, node in table.items() if is_named_definition(path)]
        keyword_counts = Counter(key for node in table.values() if isinstance(node, dict) for key in node)
        properties, reference_records, node_records = [], [], []
        for path, node in table.items():
            entry = {"pointer": path, "anchor": anchor(name, path), "kind": "boolean" if isinstance(node, bool) else "schema", "keywords": [] if isinstance(node, bool) else list(node)}
            if has_guide(path, node):
                entry["guideAnchor"] = anchor(name, path, "guide")
            node_records.append(entry)
            if not isinstance(node, dict):
                continue
            for field, value in node.get("properties", {}).items():
                field_path = path + "/properties/" + pointer_token(field)
                _, source = field_meaning(value, name, schemas, by_id, nodes)
                meaning_counts[source] += 1
                properties.append({"name": field, "pointer": field_path, "recordPointer": path, "anchor": anchor(name, field_path), "requiredInImmediateBranch": field in node.get("required", []), "meaningSource": source})
            if "$ref" in node:
                target = resolve_ref(name, node["$ref"], schemas, by_id, nodes)
                entry = {"pointer": path, "reference": node["$ref"]}
                if target:
                    entry.update({"targetSchema": target[0], "targetPointer": target[1], "targetAnchor": anchor(*target)})
                else:
                    unresolved_refs.append({"schema": name, **entry})
                reference_records.append(entry)
        summaries.append({
            "schema": name, "sha256": hashlib.sha256(raw[name]).hexdigest(),
            "definitionCount": len(definitions), "topLevelDefinitionCount": len(schema.get("$defs", {})),
            "propertyDeclarations": len(properties), "propertyGroups": sum(isinstance(node, dict) and "properties" in node for node in table.values()),
            "schemaNodes": len(table), "booleanSchemaNodes": sum(isinstance(node, bool) for node in table.values()),
            "documentedSchemaNodes": len(node_records), "documentedPropertyDeclarations": len(properties),
            "guideSections": len(guides), "referenceCount": len(reference_records),
            "keywordOccurrences": dict(sorted(keyword_counts.items())),
            "definitions": [{"name": path.rsplit("/", 1)[-1].replace("~1", "/").replace("~0", "~"), "pointer": path, "anchor": anchor(name, path), "guideAnchor": anchor(name, path, "guide")} for path, _ in definitions],
            "properties": properties, "references": reference_records, "nodes": node_records,
        })
        lines += [
            '<a id="' + anchor(name, "#", "family") + '"></a>', "",
            "## " + schema.get("title", name), "",
            "Exact source: [" + name + "](../schema/" + name + "). Normative behavior: " + meaning_links(name) + ".", "",
            "Named definitions: **" + str(len(definitions)) + "**; property declarations: **" + str(len(properties)) + "**; documented schema nodes: **" + str(len(table)) + "**.", "",
            "### Named-definition index", "", "| Definition | Schema pointer | Shape |", "|---|---|---|",
        ]
        for path, node in definitions:
            lines.append("| " + ref_link(name, path, nodes, label=path.rsplit("/", 1)[-1]) + " | " + code(path) + " | " + type_summary(node, name, schemas, by_id, nodes) + " |")
        lines += ["", "### Record and type guides", ""]
        for path, node in guides:
            lines += ['<a id="' + anchor(name, path, "guide") + '"></a>', "", "#### " + code(path), "",
                      "Shape: " + type_summary(node, name, schemas, by_id, nodes) + ". [Exact local keywords and child schemas](#" + anchor(name, path) + ").", ""]
            if isinstance(node, bool):
                lines += ["This boolean schema " + ("accepts any value." if node else "rejects every value."), ""]
                continue
            if node.get("description"):
                lines += [node["description"], ""]
            for keyword in ("required", "dependentRequired"):
                if keyword in node:
                    lines += ["**" + keyword + ":** " + exact(node[keyword]) + ". This applies even to names not repeated in the field table below.", ""]
            if "properties" in node:
                lines += ["| Field | Value type or linked definition | Required here | Structural constraints | Meaning |", "|---|---|---|---|---|"]
                for field, value in node["properties"].items():
                    field_path = path + "/properties/" + pointer_token(field)
                    meaning, _ = field_meaning(value, name, schemas, by_id, nodes)
                    lines.append("| " + ref_link(name, field_path, nodes, label=field) + " | " + type_summary(value, name, schemas, by_id, nodes) + " | " + ("yes" if field in node.get("required", []) else "not required by this record alone") + " | " + compact_conditions(value) + " | " + cell(meaning) + " |")
                lines.append("")
            children = [child for child in schema_children(node, path) if child[0] not in ("properties", "$defs", "definitions")]
            if children:
                lines += ["| Rule / branch | Exact child schema | Immediate conditions |", "|---|---|---|"]
                for keyword, member, child_path, child in children:
                    label = keyword if member is None else keyword + "[" + member + "]"
                    lines.append("| " + code(label) + " | " + ref_link(name, child_path, nodes) + " | " + compact_conditions(child) + " |")
                lines.append("")
            scalars = {key: value for key, value in local_values(node).items() if key not in ("description", "title", "$id", "$schema", "required", "dependentRequired")}
            if scalars:
                lines += ["Other exact local keyword values: " + exact(scalars) + ".", ""]
            if any(key in node for key in ("if", "then", "else", "not", "oneOf", "anyOf", "allOf")):
                lines += ["Apply branches using the glossary's operator semantics. An `if` test is not a standalone requirement, `not` excludes a matching combination, and `oneOf` permits exactly one matching branch.", ""]
        lines += ["### Exact schema-node register", "",
                  "Every node is listed below. **Local values** are exact JSON for non-child keywords, including annotations and complete `required`/`dependentRequired` values. **Child schemas** lists every schema-bearing keyword, member name or branch index in source order. These links retain the full structure without repeating ancestor trees. A boolean row is the exact boolean schema. Empty local values do not cancel child constraints.", "",
                  "| Schema pointer | Local values: exact JSON | Child schemas |", "|---|---|---|"]
        for path, node in table.items():
            label = '<a id="' + anchor(name, path) + '"></a>' + code(path)
            if has_guide(path, node):
                label += " [guide](#" + anchor(name, path, "guide") + ")"
            children = []
            for keyword, member, child_path, child in schema_children(node, path):
                child_label = keyword if member is None else keyword + "/" + member
                children.append(ref_link(name, child_path, nodes, label=child_label))
            if isinstance(node, dict) and "$ref" in node:
                target = resolve_ref(name, node["$ref"], schemas, by_id, nodes)
                if target:
                    children.append("reference target: " + ref_link(*target, nodes))
            lines.append("| " + label + " | " + exact(local_values(node)) + " | " + ("; ".join(children) if children else "none") + " |")
        lines.append("")
    if unresolved_refs:
        raise ValueError("Reference has unresolved schema targets: " + json.dumps(unresolved_refs))
    counts = {
        "currentSchemas": len(summaries),
        "totalNamedDefinitions": sum(item["definitionCount"] for item in summaries),
        "totalTopLevelDefinitions": sum(item["topLevelDefinitionCount"] for item in summaries),
        "totalPropertyDeclarations": sum(item["propertyDeclarations"] for item in summaries),
        "totalPropertyGroups": sum(item["propertyGroups"] for item in summaries),
        "totalSchemaNodes": sum(item["schemaNodes"] for item in summaries),
        "totalBooleanSchemaNodes": sum(item["booleanSchemaNodes"] for item in summaries),
        "totalGuideSections": sum(item["guideSections"] for item in summaries),
        "totalSchemaReferences": sum(item["referenceCount"] for item in summaries),
    }
    lines += ["## Generation and coverage boundary", "",
              "The [coverage report](SCHEMA_COVERAGE.json) records source hashes, every definition, property declaration, schema-node anchor, reference target and keyword occurrence. Documented property declarations: **" + str(counts["totalPropertyDeclarations"]) + "**; named definitions: **" + str(counts["totalNamedDefinitions"]) + "**; schema nodes: **" + str(counts["totalSchemaNodes"]) + "**. These counts include inherited and conditional repetitions; they do not measure musical feature coverage or application interoperability.", "",
              "Regenerate with `python tools/build_reference.py` from the release directory, or invoke the script by absolute path. Generation reads only bundled schemas and writes this reference and its coverage JSON. It does not execute music engines, validate converters, or check complete cross-object semantics. Rebuild publication checksums after regeneration.", ""]
    coverage = {
        "release": "5.4.0", **counts,
        "countingRule": "Every explicit properties declaration in each current schema, including inherited/conditional duplicates; not number of distinct semantic features. Named definitions include nested $defs. Schema-node counts include booleans and exclude literal annotation/default/example data.",
        "documentationScope": ["Every current root and named definition", "Every explicit property declaration", "Every primitive, map, union, branch, array-item and boolean schema node", "Every local keyword value and child-schema relationship", "Every bundled current schema reference", "Structural explanations and normative semantic links; no invented field authority or units"],
        "keywordOccurrences": dict(sorted(all_keywords.items())),
        "fieldMeaningSources": dict(sorted(meaning_counts.items())),
        "unresolvedReferences": unresolved_refs,
        "verificationPerformed": False,
        "generationScope": "Documentation enumeration and exact source hashes only; no validators, engine execution or tests were run for this release.",
        "notClaimed": ["Every legal instance combination has a worked example", "Schema annotations alone define all musical semantics", "Application, DSP, converter or interoperability execution", "Independent certification of normative conformance"],
        "schemas": summaries,
    }
    (ROOT / "docs/PARAMETER_REFERENCE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "docs/SCHEMA_COVERAGE.json").write_text(json.dumps(coverage, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({**counts, "unresolvedReferences": len(unresolved_refs), "referenceBytes": (ROOT / "docs/PARAMETER_REFERENCE.md").stat().st_size, "coverageBytes": (ROOT / "docs/SCHEMA_COVERAGE.json").stat().st_size}))


if __name__ == "__main__":
    build()
