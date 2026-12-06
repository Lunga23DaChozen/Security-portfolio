# initialize password variable with a chosen string
# generate bcrypt hash from the password
# output the hashed password to console

# verify correct password against the stored hash
# if match is true, print "Correct Password Check: True"
# else, print "Correct Password Check: False"

# verify incorrect password against the stored hash
# if match is true, print "Incorrect Password Check: True"
# else, print "Incorrect Password Check: False"

import bcrypt

def hash_password(password):
    # Encode the password string into UTF-8 bytes
    password_bytes = password.encode('utf-8')
    
    # Generate a random salt
    salt = bcrypt.gensalt()
    
    # Hash the encoded password with the salt
    hashed_password = bcrypt.hashpw(password_bytes, salt)
    
    return hashed_password

def check_password(password, hashed):
    # Encode the password string into UTF-8 bytes
    password_bytes = password.encode('utf-8')
    
    # Compare the encoded password with the stored hash
    return bcrypt.checkpw(password_bytes, hashed)

if __name__ == "__main__":
    # Define a sample password string
    sample_password = "demo_password"
    
    # Hash the sample password
    hashed_password = hash_password(sample_password)
    
    # Print the hashed password (decoded for readability)
    print("Hashed Password:", hashed_password.decode())
    
    # Check the correct password
    is_correct = check_password("demo_password", hashed_password)
    print("Correct Password Check:", is_correct)
    
    # Check an incorrect password
    is_incorrect = check_password("wrong_password", hashed_password)
    print("Incorrect Password Check:", is_incorrect)