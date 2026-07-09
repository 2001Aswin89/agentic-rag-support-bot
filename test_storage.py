from storage.local_storage import LocalStorage

storage = LocalStorage()

content = storage.get_document(
    "ecommerce_policy.txt"
)

print(content)