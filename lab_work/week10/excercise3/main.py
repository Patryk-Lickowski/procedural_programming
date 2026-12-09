import hashlib


def verify_letter(message, given_hash):
    # Encode the message to bytes and compute its SHA-256 hash
    hash_object = hashlib.sha256(message.encode())
    calculated_hash = hash_object.hexdigest()

    # Compare the newly calculated hash with the given hash
    if calculated_hash == given_hash:
        print("The message has NOT been altered.")
    else:
        print("The message HAS been altered.")


# Test values
message = "meet me at 5 pm at the park"
given_hash = "b159975421a6c038f710e11370589c8beaf412c897e65d3e21599693ac1e5690"

# Run the verification function
verify_letter(message, given_hash)
