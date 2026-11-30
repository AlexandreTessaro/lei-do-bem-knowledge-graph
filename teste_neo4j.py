import os

from dotenv import load_dotenv
from neo4j import GraphDatabase

# Credentials come from the .env file (see README): NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD
load_dotenv()

URI = os.getenv("NEO4J_URI", "neo4j://127.0.0.1:7687")
AUTH = (os.getenv("NEO4J_USER", "neo4j"), os.getenv("NEO4J_PASSWORD"))

with GraphDatabase.driver(URI, auth=AUTH) as driver:
    driver.verify_connectivity()
    print("Connected to Neo4j")
