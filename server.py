from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("drug-info")

@mcp.tool()
def get_drug_info(drug_name: str) -> str:
    """Get FDA information about a medication including its uses, 
    side effects, warnings, and dosage instructions"""
    
    def fetch_drug(url):
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            if data.get("results"):
                return data["results"][0]
        return None
    
    # try brand name first (most accurate)
    result = fetch_drug(
        f"https://api.fda.gov/drug/label.json?search=openfda.brand_name:{drug_name}&limit=1"
    )
    
    # fall back to generic name
    if not result:
        result = fetch_drug(
            f"https://api.fda.gov/drug/label.json?search=openfda.generic_name:{drug_name}&limit=1"
        )
    
    # fall back to broad search
    if not result:
        result = fetch_drug(
            f"https://api.fda.gov/drug/label.json?search={drug_name}&limit=1"
        )
    
    if not result:
        return f"No FDA information found for {drug_name}"
    
    info = []

    if "purpose" in result:
        info.append(f"Purpose: {result['purpose'][0][:500]}")
    if "indications_and_usage" in result:
        info.append(f"Indications and Usage: {result['indications_and_usage'][0][:500]}")
    if "warnings" in result:
        info.append(f"Warnings: {result['warnings'][0][:500]}")
    if "dosage_and_administration" in result:
        info.append(f"Dosage and Administration: {result['dosage_and_administration'][0][:500]}")
    if "adverse_reactions" in result:
        info.append(f"Adverse Reactions: {result['adverse_reactions'][0][:500]}")
    
    return "\n\n".join(info) if info else f"No detailed information available for {drug_name}"

if __name__ == "__main__":
    mcp.run()