#!/usr/bin/env python3
"""Prove the proposed contracts accept valid instances and reject the failures they exist to stop.

Run:  python3 -I validate_contracts.py      (needs the 'jsonschema' package)
The fixtures describe a fictional test application; they are not records of any real system.
"""
import copy
import json
import pathlib
import sys

from jsonschema import Draft202012Validator, FormatChecker

HERE = pathlib.Path(__file__).resolve().parent
SHA1, SHA256 = "a" * 40, "b" * 64


def load(name):
    schema = json.loads((HERE / name).read_text())
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


MANIFEST = {
    "schema_version": "0.1",
    "application": {"id": "sample-orders", "name": "Sample Orders (test application)", "owner": "test-owner-role",
                    "data_classification": "internal", "model_egress": "prohibited"},
    "repository": {"slug": "example-org/sample-orders", "default_branch": "main"},
    "components": [{
        "id": "api", "kind": "api", "service_name": "sample-orders-api", "source_paths": ["src/api"],
        "health": [
            {"id": "alive", "type": "liveness", "method": "http", "target": "/health/live", "expect": "status 200"},
            {"id": "orders-fresh", "type": "functional", "method": "metric",
             "target": "orders_last_success_timestamp_seconds", "expect": "recent", "max_age_seconds": 900}],
        "telemetry": {"logs": {"status": "implemented", "source": "stdout json"},
                      "metrics": {"status": "implemented", "source": "/metrics"},
                      "traces": {"status": "not_applicable", "reason": "single process, no downstream calls"}}}],
    "interfaces": {"provides": [{"contract_id": "sample.orders.v1", "protocol": "http", "version": "1"}], "consumes": []},
    "dependencies": [], "datastores": [], "schedules": [],
    "revision_attestation": {"method": "http_endpoint", "location": "/build.json"},
    "graph": {"producer": "graphify", "snapshot_convention": "engine intelligence store keyed by revision"},
    "documentation": [{"kind": "runbook", "path": "docs/runbook.md"}],
    "diagnostics": {"capabilities": ["logs.search", "metrics.query", "health.read", "graph.query"]},
    "unknowns": [],
}

DEPLOYMENT = {
    "schema_version": "0.1", "application_id": "sample-orders", "environment": "test",
    "deployed_utc": "2026-01-01T00:00:00Z", "release_authority_ref": "test fixture",
    "components": [{
        "component_id": "api", "repository": "example-org/sample-orders", "revision": SHA1,
        "build_identity": "sha256:" + SHA256, "manifest_sha256": SHA256,
        "attestation": {"observed_revision": SHA1, "observed_utc": "2026-01-01T00:01:00Z", "method": "http_endpoint"},
        "graph": {"state": "current", "producer_version": "0", "config_sha256": SHA256, "snapshot_sha256": SHA256}}],
}

OFR = {
    "schema_version": "0.1",
    "incident": {"id": "OFR-sample-orders-20260101-001", "environment": "test", "opened_utc": "2026-01-01T01:00:00Z",
                 "status": "draft", "author_role": "VIRGIL", "author_instance": "fixture"},
    "scope": [{"application": "sample-orders", "component": "api"}], "severity": "sev3", "impact": "orders delayed",
    "timeline": [], "symptoms": ["freshness bound exceeded"],
    "evidence": [{"id": "E1", "kind": "metric", "adapter": "metrics", "query": "orders_last_success_timestamp_seconds",
                  "collected_utc": "2026-01-01T01:00:00Z", "sha256": SHA256}],
    "deployment": [{"application": "sample-orders", "deployed_revision": SHA1, "revision_evidence": "E1", "graph_state": "current"}],
    "findings": [{"statement": "last success is stale", "class": "verified", "evidence": ["E1"]}],
    "hypotheses": [{"statement": "consumer stalled", "confidence": "low", "supports": ["E1"], "contradicts": [],
                    "disproved_by": "consumer processing events in the window"}],
    "alternatives_considered": [], "missing_evidence": ["consumer logs"],
    "remediation": {"recommendation": "investigate consumer", "change_impact": "unknown"},
    "regression_tests": [], "recovery": "none proposed", "verification_required": ["freshness within bound"],
    "actions_performed": {"derived_from": "adapter_audit_log", "enforcement_profile": "enforced",
                          "enforcement_evidence_ref": "doctor run", "audit_log_ref": "audit.jsonl",
                          "audit_log_sha256": SHA256, "adapter_calls": 1, "mutating_calls": 0, "reads": ["metrics query"]},
    "authority": "RECOMMENDATION_ONLY",
    "handling": {"classification": "internal", "redaction_applied": True, "retain_until": "2026-04-01"},
}


def change(doc, path, value):
    out = copy.deepcopy(doc)
    node = out
    for key in path[:-1]:
        node = node[key]
    if value is DELETE:
        del node[path[-1]]
    else:
        node[path[-1]] = value
    return out


DELETE = object()
CASES = {
    "operations-manifest.schema.json": (MANIFEST, {
        "graph missing": (["graph"], DELETE),
        "functional check without freshness bound": (["components", 0, "health", 1, "max_age_seconds"], DELETE),
        "not_applicable signal without reason": (["components", 0, "telemetry", "traces"], {"status": "not_applicable"}),
        "deployed revision smuggled into source file": (["revision"], SHA1),
        "unknown diagnostic capability": (["diagnostics", "capabilities"], ["shell.execute"]),
        "model egress undeclared": (["application", "model_egress"], DELETE)}),
    "deployment-record.schema.json": (DEPLOYMENT, {
        "abbreviated revision": (["components", 0, "revision"], "abc1234"),
        "current graph without provenance": (["components", 0, "graph"], {"state": "current"}),
        "no release authority": (["release_authority_ref"], DELETE)}),
    "ofr.schema.json": (OFR, {
        "mutating call under enforced profile": (["actions_performed", "mutating_calls"], 1),
        "advisory profile claiming zero mutations": (["actions_performed"], dict(OFR["actions_performed"], enforcement_profile="advisory")),
        "actions block self-declared": (["actions_performed"], {"mutations": "NONE", "reads": []}),
        "report claiming implementation authority": (["authority"], "IMPLEMENT"),
        "verified finding without evidence": (["findings", 0, "evidence"], []),
        "hypothesis without disproof condition": (["hypotheses", 0, "disproved_by"], DELETE),
        "bad timestamp": (["incident", "opened_utc"], "yesterday")}),
}

failed = 0
for name, (good, bad) in CASES.items():
    validator = load(name)
    errors = [e.message for e in validator.iter_errors(good)]
    print(f"{'PASS' if not errors else 'FAIL'}  {name}: valid instance accepted {errors[:3] if errors else ''}")
    failed += bool(errors)
    for label, (path, value) in bad.items():
        rejected = not validator.is_valid(change(good, path, value))
        print(f"{'PASS' if rejected else 'FAIL'}  {name}: rejects {label}")
        failed += not rejected

checklist = json.loads((HERE / "commissioning-checklist.json").read_text())
ids = [i["id"] for i in checklist["items"]]
states = set(checklist["result_states"])
checks = {"checklist ids unique": len(ids) == len(set(ids)),
          "every item has a section": all(i["section"] in checklist["sections"] for i in checklist["items"]),
          "deferral state defined": "AWAITING_SOURCE" in states and any(i["deferrable_until_source"] for i in checklist["items"])}
for label, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'}  checklist: {label}")
    failed += not ok
print(f"{failed} failure(s)")
sys.exit(1 if failed else 0)
