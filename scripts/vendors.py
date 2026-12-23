"""vendors.py - vendors missing something required for a data class."""
NEEDS = {"personal": {"dpa", "no_training", "company_account"},
         "confidential": {"no_training", "company_account"},
         "internal": {"company_account"}}

def gaps(vendor, data_class):
    return sorted(NEEDS.get(data_class, set()) - set(vendor["has"]))

if __name__ == "__main__":
    print(gaps({"name": "ExampleBuilder", "has": ["company_account"]}, "personal"))
