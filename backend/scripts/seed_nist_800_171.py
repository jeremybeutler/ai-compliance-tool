import pandas as pd
from sqlalchemy.orm import Session
import re
from app.core.database import SessionLocal
from app.models.framework import Framework
from app.models.requirement import Requirement

FRAMEWORK_NAME = "NIST SP 800-171"
FRAMEWORK_VERSION = "Rev. 2"
FRAMEWORK_DESCRIPTION = (
    "Protecting Controlled Unclassified Information in "
    "Nonfederal Systems and Organizations"
)

XLSX_PATH = "scripts/data/cprt_SP_800_171_2_0_0_02-04-2026.xlsx"

def parse_requirement(line: str) -> tuple[str, str]:
    """
    Extracts requirement ID and text from a string like:
    '(3.1.1): Limit system access to authorized users...'
    """
    if not line or not isinstance(line, str):
        raise ValueError(f"Invalid requirement format: {line}")

    match = re.match(r"\(([\d.]+)\):\s*(.+)", line.strip())
    if not match:
        raise ValueError(f"Invalid requirement format: {line}")

    requirement_id = match.group(1)
    requirement_text = match.group(2)

    return requirement_id, requirement_text


def get_or_create_framework(db: Session) -> Framework:
    framework = (
        db.query(Framework)
        .filter_by(name=FRAMEWORK_NAME, version=FRAMEWORK_VERSION)
        .first()
    )

    if not framework:
        framework = Framework(
            name=FRAMEWORK_NAME,
            version=FRAMEWORK_VERSION,
            description=FRAMEWORK_DESCRIPTION,
        )
        db.add(framework)
        db.commit()
        db.refresh(framework)

    return framework


def main():
    df = pd.read_excel(XLSX_PATH)

    # Normalize column names
    df.columns = [c.strip().lower() for c in df.columns]

    db = SessionLocal()
    framework = get_or_create_framework(db)

    # Build lookup table
    consolidated_data = {}

    for _, row in df.iterrows():
        family = row.get("family")
        requirement = row.get("requirement")
        discussion = row.get("discussion")

        # Skip rows with missing or invalid requirement
        if not requirement or pd.isna(requirement):
            continue

        try:
            requirement_id, requirement_text = parse_requirement(requirement)
        except ValueError as e:
            print(f"Skipping row due to error: {e}")
            continue

        if requirement_id:
            consolidated_data[requirement_id] = {
                "family": family,
                "requirement_text": requirement_text,
                "discussion": discussion,
            }

    created = 0

    for control_id, data in consolidated_data.items():
        requirement_text = data["requirement_text"]
        discussion = data["discussion"]

        if not requirement_text:
            continue

        exists = (
            db.query(Requirement)
            .filter_by(framework_id=framework.id, control_id=control_id)
            .first()
        )

        if exists:
            continue

        req = Requirement(
            framework_id=framework.id,
            control_id=control_id,
            title=requirement_text,
            description=discussion,
        )

        db.add(req)
        created += 1

    db.commit()
    db.close()

    print(f"Seeded {created} requirements with discussion-based descriptions.")


if __name__ == "__main__":
    main()

