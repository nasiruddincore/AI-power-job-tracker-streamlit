import io
import pandas as pd
from sqlalchemy.orm import Session
from app.db import STAGES, Application


def parse_jd_quick_add(jd_text: str, url: str | None = None) -> dict[str, str | None]:
    raw = (jd_text or "").strip()
    role_title = "Software / Data Role"
    company_name = "Target Company"

    for line in raw.splitlines():
        clean = line.strip()
        if not clean:
            continue
        lower = clean.lower()
        if lower.startswith(("role:", "position:", "title:")):
            role_title = clean.split(":", 1)[1].strip()[:160] or role_title
        elif lower.startswith(("company:", "organization:", "employer:")):
            company_name = clean.split(":", 1)[1].strip()[:160] or company_name

    if role_title == "Software / Data Role":
        first_line = next((l.strip() for l in raw.splitlines() if l.strip()), "")
        if first_line and len(first_line) <= 120:
            role_title = first_line

    return {
        "company_name": company_name,
        "role_title": role_title,
        "url": (url or "").strip() or None,
        "jd_text": raw,
    }


def import_applications_from_csv(db: Session, user_id: int, csv_bytes: bytes) -> tuple[int, list[str]]:
    errors: list[str] = []
    try:
        df = pd.read_csv(io.BytesIO(csv_bytes))
    except Exception as exc:
        return 0, [f"Could not read CSV file: {exc}"]

    if df.empty:
        return 0, ["CSV file contains no rows."]

    df.columns = [str(c).strip().lower() for c in df.columns]
    if "roletitle" not in df.columns and "role_title" not in df.columns and "role" not in df.columns:
        return 0, ["CSV must include a role column (`roleTitle`, `role_title`, or `role`)."]

    imported_count = 0
    for idx, row in df.iterrows():
        role_val = (
            row.get("roletitle")
            or row.get("role_title")
            or row.get("role")
            or ""
        )
        role_str = str(role_val).strip() if pd.notna(role_val) else ""
        if not role_str:
            errors.append(f"Row {idx + 2}: skipped because role title is empty.")
            continue

        company_val = row.get("company") or row.get("company_name") or "Unknown Company"
        company_str = str(company_val).strip() if pd.notna(company_val) else "Unknown Company"

        stage_val = row.get("stage") or "SAVED"
        stage_str = str(stage_val).strip().upper() if pd.notna(stage_val) else "SAVED"
        if stage_str not in STAGES:
            stage_str = "SAVED"

        loc_val = row.get("location")
        src_val = row.get("source")
        url_val = row.get("url")

        app_row = Application(
            user_id=user_id,
            company_name=company_str[:160],
            role_title=role_str[:160],
            location=str(loc_val).strip()[:120] if pd.notna(loc_val) else None,
            source=str(src_val).strip()[:100] if pd.notna(src_val) else "CSV Import",
            url=str(url_val).strip()[:500] if pd.notna(url_val) else None,
            stage=stage_str,
        )
        db.add(app_row)
        imported_count += 1

    db.commit()
    return imported_count, errors