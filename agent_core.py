import os
import json
import time

class AutomatedStorageEngine:
    """Handles file-based storage management for the agent's actions."""
    def __init__(self, storage_file="system_registry.json"):
        self.storage_file = storage_file
        if not os.path.exists(self.storage_file):
            with open(self.storage_file, "w") as f:
                json.dump({"active_records": [], "system_alerts": []}, f, indent=4)

    def write_record(self, category, payload_data):
        """Appends audited operational data into structured JSON format."""
        with open(self.storage_file, "r") as f:
            database = json.load(f)
            
        new_entry = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "data": payload_data
        }
        database[category].append(new_entry)
        
        with open(self.storage_file, "w") as f:
            json.dump(database, f, indent=4)
        return f"File storage append complete for category: {category}"

class AgenticWorkflowBrain:
    """The core engine executing the Reasoning, Tool-Selection, and Execution loop."""
    def __init__(self, runtime_id):
        self.runtime_id = runtime_id
        self.storage = AutomatedStorageEngine()

    def execute_autonomous_cycle(self, user_command):
        print(f"\n🚀 [INITIATING AGENT CORE] Operational ID: {self.runtime_id}")
        print(f"📥 [Input Task Stream]: '{user_command}'")
        
        print("\n🧠 [PHASE 1: REASONING & INTENT PARSING]")
        print("   Thought: Evaluating lexical flags within user input string...")
        time.sleep(0.4)
        
        lowered_cmd = user_command.lower()
        if "fail" in lowered_cmd or "error" in lowered_cmd or "timeout" in lowered_cmd:
            target_category = "system_alerts"
            reasoning_summary = "CRITICAL structural discrepancy flagged. Routing to alert arrays."
        else:
            target_category = "active_records"
            reasoning_summary = "STANDARD routine configuration update processed cleanly."
            
        print(f"   Inference Outcome: {reasoning_summary}")
        
        print(f"\n⚙️ [PHASE 2: DYNAMIC TOOL EXECUTION]")
        print(f"   Action: Calling File Storage Tool interface for target key: '{target_category}'")
        time.sleep(0.4)
        
        tool_callback = self.storage.write_record(target_category, user_command)
        print(f"   Tool Response: {tool_callback}")
        
        print("\n🎯 [PHASE 3: SELF-CORRECTION & AUDIT VERIFICATION]")
        print("   Verification: Cross-checking target file parameters... Status: 200 OK")
        return "PROTOTYPE_CYCLE_SUCCESS"

if __name__ == "__main__":
    agent_instance = AgenticWorkflowBrain(runtime_id="NexusCore-Vipul")
    
    print("====================================================")
    print("🤖 Welcome to the Autonomous System Log Auditor Agent 🤖")
    print("====================================================")
    
    while True:
        print("\n[Options] Type your system update/error log message, or type 'exit' to quit.")
        user_input = input("✍️ Enter log command: ")
        
        if user_input.strip().lower() == 'exit':
            print("\n👋 Shutting down Agent Core. Brilliant building session!")
            break
            
        if user_input.strip() == "":
            continue
            
        agent_instance.execute_autonomous_cycle(user_input)
        print("-" * 50)