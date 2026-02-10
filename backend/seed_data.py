"""
Script to seed the database with sample data for testing
"""
from app.database import SessionLocal, init_db, OrganizationData
from datetime import datetime

def seed_data():
    # Initialize database
    init_db()
    
    # Create a new database session
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_data = db.query(OrganizationData).first()
        if existing_data:
            print("Database already contains data. Skipping seeding.")
            return
        
        # Sample data for Organization A
        org_a_data = [
            {
                "title": "Organization A - Project Alpha",
                "content": "This is the detailed content for Project Alpha. This project focuses on developing a new authentication system for internal tools. The project timeline is 6 months with a budget of $200,000.",
                "organization_id": "org_L75PjCfBWC3C9Oah"
            },
            {
                "title": "Organization A - Q1 Report",
                "content": "Q1 financial report for Organization A. Revenue increased by 25% compared to last quarter. Total expenses were kept under budget by 10%. Key achievements include launching two new products and expanding the team by 5 members.",
                "organization_id": "org_L75PjCfBWC3C9Oah"
            },
            {
                "title": "Organization A - Team Meeting Notes",
                "content": "Meeting notes from the weekly team sync. Discussed upcoming deadlines, resource allocation, and new client requirements. Action items include updating the project roadmap and scheduling one-on-one meetings with team members.",
                "organization_id": "org_L75PjCfBWC3C9Oah"
            }
        ]
        
        # Sample data for Organization B
        org_b_data = [
            {
                "title": "Organization B - Marketing Strategy",
                "content": "Comprehensive marketing strategy for Q2. Focus areas include social media campaigns, content marketing, and partnership opportunities. Budget allocation: 40% digital ads, 30% content creation, 30% events and partnerships.",
                "organization_id": "org_5hxXnPWOnauklh2a"
            },
            {
                "title": "Organization B - Product Roadmap",
                "content": "Product development roadmap for the next 12 months. Phase 1: User research and design (2 months). Phase 2: MVP development (4 months). Phase 3: Beta testing and iterations (3 months). Phase 4: Public launch (1 month).",
                "organization_id": "org_5hxXnPWOnauklh2a"
            },
            {
                "title": "Organization B - HR Policies",
                "content": "Updated HR policies and guidelines. Includes remote work policy, vacation policy, performance review process, and employee benefits. All employees must review and acknowledge these policies by end of month.",
                "organization_id": "org_5hxXnPWOnauklh2a"
            }
        ]
        
        # Insert Organization A data
        for item in org_a_data:
            data = OrganizationData(**item)
            db.add(data)
        
        # Insert Organization B data
        for item in org_b_data:
            data = OrganizationData(**item)
            db.add(data)
        
        db.commit()
        print("✅ Database seeded successfully with sample data!")
        print("\n⚠️  IMPORTANT: Replace 'org_REPLACE_WITH_ORG_A_ID' and 'org_REPLACE_WITH_ORG_B_ID' in the database with your actual Auth0 organization IDs")
        print("\nTo update the organization IDs:")
        print("1. Get your organization IDs from Auth0 Dashboard")
        print("2. Update the records in the database with the correct IDs")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
