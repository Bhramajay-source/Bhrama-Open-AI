import asyncio
from bhrama_core import InvariantCore

async def launch_bhrama_node():
    # Initialize the Sovereign Engine
    bhrama = InvariantCore(node_location="Hannover-Central")
    
    print("\n" + "="*50)
    print("      BHRAMA ABSOLUTE INTELLIGENCE NODE")
    print("      Lead Architect: Dr. J. Selvadurai")
    print("="*50)
    
    # 1. System Health Check
    status = bhrama.get_system_status()
    print(f"STATUS: {status['State']} | STABILITY: {status['Stability_K']}")
    print(f"NODE: {status['Node']} | VERSION: {bhrama.version}\n")

    # 2. Example: Social Safety Sync (PKS 2026 Analysis)
    # Using the 794 local knife attack precursors as the entropy point
    local_crime_entropy = 794 
    safety_score = bhrama.get_social_stability(local_crime_entropy)
    print(f"[SOCIAL] Local Stability Resonance: {safety_score}")

    # 3. Example: Ecological Sync (LIFE 'RePeat' Moor Data)
    current_moor_emissions = 12500 
    eco_sync = bhrama.calculate_nature_sync(current_moor_emissions)
    print(f"[NATURE] LIFE 'RePeat' Sequestration Delta: {eco_sync}")

    # 4. Intent Interaction (The Language of Bhrama)
    print("\n--- NEW INTENT INGESTION ---")
    user_intent = "Restore the Hannover moor and ensure a safe home for the children."
    
    if await bhrama.validate_intent(user_intent):
        print("RESULT: Intent aligned with the Invariant Floor. Executing Truth State.")
    else:
        print("RESULT: Intent violates Universal Symmetry. Action blocked.")

    print("\n" + "="*50)
    print("      BHRAMA NODE: STANDING BY FOR INPUT")
    print("="*50 + "\n")

if __name__ == "__main__":
    try:
        asyncio.run(launch_bhrama_node())
    except KeyboardInterrupt:
        print("\nNode gracefully hibernating. The Invariant remains.")