"""
Script to update organization IDs in the database with actual Auth0 organization IDs
"""
from app.database import SessionLocal, OrganizationData
import sys

def update_org_ids(org_a_id, org_b_id):
    db = SessionLocal()
    
    try:
        # Update Organization A records
        org_a_records = db.query(OrganizationData).filter(
            OrganizationData.organization_id == "org_REPLACE_WITH_ORG_A_ID"
        ).all()
        
        for record in org_a_records:
            record.organization_id = org_a_id
        
        # Update Organization B records
        org_b_records = db.query(OrganizationData).filter(
            OrganizationData.organization_id == "org_REPLACE_WITH_ORG_B_ID"
        ).all()
        
        for record in org_b_records:
            record.organization_id = org_b_id
        
        db.commit()
        print(f"✅ Successfully updated {len(org_a_records)} records for Organization A")
        print(f"✅ Successfully updated {len(org_b_records)} records for Organization B")
        
    except Exception as e:
        print(f"❌ Error updating organization IDs: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python update_org_ids.py org_L75PjCfBWC3C9Oah org_5hxXnPWOnauklh2a")
        print("Example: python update_org_ids.py org_abc123 org_xyz789")
        sys.exit(1)
    
    org_a_id = sys.argv[1]
    org_b_id = sys.argv[2]
    
    print(f"Updating Organization A ID to: {org_a_id}")
    print(f"Updating Organization B ID to: {org_b_id}")
    
    update_org_ids(org_a_id, org_b_id)
