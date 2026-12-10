# Ollama Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# Supported Resources
SUPPORTED_RESOURCES = [
    "EC2",
    "Security Group",
    "Firewall",
    "Azure VM",
    "Virtual Machine",
    "Network ACL",
    "VPC",
    "Load Balancer",
]

# Supported Actions
SUPPORTED_ACTIONS = [
    "allow",
    "deny",
]

# Common Service Ports
COMMON_PORTS = {
    "ssh": 22,
    "http": 80,
    "https": 443,
    "ftp": 21,
    "rdp": 3389,
    "dns": 53,
    "smtp": 25,
    "mysql": 3306,
    "postgresql": 5432,
    "mongodb": 27017,
    "redis": 6379,
}