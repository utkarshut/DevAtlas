import re

GENERIC_PATTERNS = {
    "performance": [
        "OnPush", "cache", "memo", "lazy", "throttle", "debounce",
        "optimiz", "HMR"
    ],
    "dependency_injection": [
        "@Inject", "@Autowired", "inject(", "constructor("
    ],
    "api": [
        "@RequestMapping", "@GetMapping", "fetch(", "http", "axios"
    ],
    "state_management": [
        "signal(", "BehaviorSubject", "useState", "store"
    ],
    "event_handling": [
        "EventEmitter", "addEventListener", "emit("
    ]
}


def extract_concepts(content: str):
    content_lower = content.lower()
    detected = set()

    for concept, patterns in GENERIC_PATTERNS.items():
        for p in patterns:
            if p.lower() in content_lower:
                detected.add(concept)
                break

    return list(detected)