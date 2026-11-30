# Kerala Panchayat Building Rules 2019 - notes

Grama panchayat sites are governed by **KPBR 2019** (G.O.(P) No.78/2019/LSGD, S.R.O. 829/2019) as amended, not KMBR.
The two rule sets share structure and rule numbering for most chapters, and the 2025 amendments were issued for both
on the same dates. They are **not identical**: the Panchayat rules distinguish Category I and Category II panchayats
for coverage and FSI, and several tables differ.

This repository does not ship a KPBR rule file. For a panchayat project the pre-check runs on KMBR values and marks
the rule set as REVIEW. Before G1 the architect should either:
- confirm each value used against KPBR and note the differences in `04_compliance/rule_queries.md`, or
- copy `kmbr_2019.yaml` to `kpbr_2019.yaml`, correct the tables, and point `scripts/kbs/compliance.py` (`RULES_FILE`)
  at it for that project.
