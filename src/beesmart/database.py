import os
from neo4j import GraphDatabase
from .models import Node

class Database:
    def __init__(self, uri, user, password):
        # The driver is the main entry point to the database
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def close(self):
        # Close the connection when the app shuts down
        self.driver.close()

    def create_node(self, node: Node):
        # Use a session to run a query
        with self.driver.session() as session:
            # The write_transaction function handles begin/commit/rollback
            result = session.write_transaction(self._create_node_tx, node)
            return result

    @staticmethod
    def _create_node_tx(tx, node: Node):
        # This is the Cypher query to create a node
        # We use parameters ($node_data) to prevent injection attacks
        query = (
            "CREATE (n:Node {id: $node_data.id, label: $node_data.label, "
            "node_type: $node_data.node_type}) "
            "RETURN n"
        )
        result = tx.run(query, node_data=node.model_dump())
        return result.single()[0]

# --- Read credentials from environment variables ---
# It's better to set these in your terminal than to hardcode them
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "password")

# Create a single database instance to be used by the app
db = Database(uri=NEO4J_URI, user=NEO4J_USER, password=NEO4J_PASSWORD)