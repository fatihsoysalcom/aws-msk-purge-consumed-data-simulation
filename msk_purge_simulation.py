import time

class MSKExpressBrokerSimulator:
    """
    Simulates AWS MSK Express Brokers 'DeleteRecords: Purge Consumed Data'
    feature to reduce storage costs by removing processed messages.
    """
    def __init__(self):
        # Partition storage: mapping partition_id to list of messages
        self.storage = {
            0: [{"offset": i, "data": f"log_payload_{i}", "consumed": True} for i in range(1, 10)]
        }
        # Mark a few recent ones as not yet consumed
        self.storage[0].append({"offset": 10, "data": "log_payload_10", "consumed": False})
        self.storage[0].append({"offset": 11, "data": "log_payload_11", "consumed": False})

    def get_storage_stats(self):
        total_messages = sum(len(msgs) for msgs in self.storage.values())
        return total_messages

    def purge_consumed_data(self, partition_id):
        """
        Demonstrates the core concept: deleting records up to the consumer offset
        to free up disk space and reduce storage costs.
        """
        if partition_id not in self.storage:
            print(f"Partition {partition_id} does not exist.")
            return

        initial_count = len(self.storage[partition_id])
        
        # Filter out messages that have been consumed (simulate DeleteRecords API)
        retained_messages = [msg for msg in self.storage[partition_id] if not msg["consumed"]]
        
        purged_count = initial_count - len(retained_messages)
        self.storage[partition_id] = retained_messages
        
        print(f"[Purge Action] Partition {partition_id}: Removed {purged_count} consumed messages.")
        print(f"[Cost Optimization] Storage freed. Active messages remaining: {len(retained_messages)}\n")

if __name__ == "==main__":
    print("--- MSK Express Brokers Purge Simulation ---")
    broker = MSKExpressBrokerSimulator();
    
    print(f"Initial total messages in broker: {broker.get_storage_stats()}")
    print("Partition 0 contains both consumed and unconsumed (active) logs.\n")
    
    # Simulate the trigger of 'DeleteRecords: Purge Consumed Data'
    time.sleep(1)
    broker.purge_consumed_data(partition_id=0)
    
    print(f"Final total messages in broker: {broker.get_storage_stats()}")
    print("Storage successfully optimized without affecting unconsumed consumer offsets.")
