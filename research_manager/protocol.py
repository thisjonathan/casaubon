"""Closed worker contracts. The same schema drives Codex and local validation."""

from .policy import INVESTIGATIONS, ROLES, relative, require, string


def obj(**properties):
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def array(items, minimum=0):
    return {"type": "array", "items": items, "minItems": minimum, "maxItems": 32}


def choice(*values):
    return {"type": "string", "enum": list(values)}


TEXT = {"type": "string", "minLength": 1, "maxLength": 4096}
OPTIONAL = {"type": "string", "maxLength": 4096}


def proposal(roles):
    return obj(role=choice(*roles), question=TEXT, accept=array(TEXT, 1), why=TEXT)


CLAIM = obj(
    kind=choice("text", "interpretation", "computation", "proof", "conjecture"),
    statement=TEXT,
    evidence=array(TEXT),
    scope=TEXT,
)
RESULT = obj(
    outcome=choice("supported", "refuted", "bounded_negative", "partial", "blocked"),
    summary=TEXT,
    claims=array(CLAIM),
    reproduction=array(TEXT),
    limitations=array(TEXT),
    objection=TEXT,
    question_for_owner=OPTIONAL,
    artifacts=array(TEXT),
    followups=array(proposal(ROLES)),
)
CRITIC = obj(
    verdict=choice("pass", "challenge", "inconclusive", "refuted"),
    observed=array(TEXT, 1),
    objection=TEXT,
    reproduction=TEXT,
    reproduction_status=choice("reproduced", "not_reproduced", "not_attempted"),
    criteria_basis=choice("computation", "human_judgment"),
    qualifications=array(TEXT),
    unresolved=array(TEXT),
    followups=array(proposal((*INVESTIGATIONS, "implement"))),
)
SEED = obj(
    key=TEXT,
    role=choice("research", "experiment", "synthesize"),
    question=TEXT,
    accept=array(TEXT, 1),
    inputs=array(TEXT),
    depends_on=array(TEXT),
    priority={"type": "integer", "minimum": 1, "maximum": 100},
)
SCHEMAS = {"work": RESULT, "critic": CRITIC, "planner": obj(seeds=array(SEED, 1))}


SCHEMAS["replan"] = obj(proposals={
    "type": "array",
    "items": obj(parent=TEXT, question=TEXT, accept=array(TEXT, 1), why=TEXT),
    "minItems": 0,
    "maxItems": 4,
})

SCHEMAS["editorial"] = obj(
    reviewed={"type": "array", "items": TEXT, "minItems": 0, "maxItems": 100},
    findings={
        "type": "array",
        "items": obj(
            kind=choice("terminology", "interpretation", "synthesis"),
            observation=TEXT,
            recommendation=TEXT,
            references={
                "type": "array",
                "items": obj(path=TEXT, quote={"type": "string", "minLength": 1, "maxLength": 300}),
                "minItems": 2,
                "maxItems": 3,
            },
        ),
        "minItems": 0,
        "maxItems": 4,
    },
)


NOTE = {"type": "string", "minLength": 1, "maxLength": 1200}
SCHEMAS["historian"] = obj(
    quotation={"type": "string", "minLength": 1, "maxLength": 300},
    minimal_reading=NOTE, rival_reading=NOTE, missing_evidence=NOTE,
)
SCHEMAS["synthesis"] = obj(
    results={
        "type": "array",
        "items": obj(task={"type": "string", "minLength": 1, "maxLength": 256},
                     finding=NOTE, limitation=NOTE),
        "minItems": 0,
        "maxItems": 5,
    },
    common_theorem=NOTE, duplicate_definitions=NOTE, modeling_choices=NOTE,
    historical_objection=NOTE, retire=NOTE, next_result=NOTE,
)


def check(schema, value):
    kind = schema["type"]
    if kind == "object":
        require(
            isinstance(value, dict) and value.keys() == schema["properties"].keys(),
            "missing or extra result keys",
        )
        for k, sub in schema["properties"].items():
            check(sub, value[k])
    elif kind == "array":
        require(
            isinstance(value, list) and schema["minItems"] <= len(value) <= schema["maxItems"],
            "invalid result list",
        )
        for v in value:
            check(schema["items"], v)
    elif kind == "integer":
        require(
            type(value) is int and schema["minimum"] <= value <= schema["maximum"], "invalid integer"
        )
    elif "enum" in schema:
        require(value in schema["enum"], "invalid enum")
    elif value != "" or schema.get("minLength"):
        string(value, schema["maxLength"])


def validate(purpose, result, *, implementation=False):
    check(SCHEMAS[purpose], result)
    if purpose == "critic" and not implementation:
        require(
            all(p["role"] in INVESTIGATIONS for p in result["followups"]), "unauthorized critic proposal"
        )
    if purpose != "work":
        return
    for claim in result["claims"]:
        require(claim["kind"] == "conjecture" or claim["evidence"], "missing evidence")
    for path in result["artifacts"]:
        relative(path)
    if result["outcome"] == "blocked":
        require(
            result["question_for_owner"].strip()
            or any(line.lower().startswith("missing: ") for line in result["limitations"]),
            "missing blocker",
        )
    if result["outcome"] == "bounded_negative":
        for label in ("domain", "strategy", "stop"):
            require(
                any(
                    v.lower().startswith(label + ": ") and v.split(":", 1)[1].strip()
                    for v in result["limitations"]
                ),
                "missing search " + label,
            )
