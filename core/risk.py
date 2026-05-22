def calculate_risk(findings):
    score = 0

    if findings.get("admin_panels"):
        score += 2

    if findings.get("uploads"):
        score += 3

    if findings.get("debug_endpoints"):
        score += 4

    if findings.get("sensitive_files"):
        score += 5

    if findings.get("graphql"):
        score += 1

    if findings.get("swagger"):
        score += 2

    if findings.get("wp_api", {}).get("enabled"):
        score += 1

    return {
        "score": score,
        "severity": (
            "LOW" if score <= 3 else
            "MEDIUM" if score <= 6 else
            "HIGH"
        )
    }