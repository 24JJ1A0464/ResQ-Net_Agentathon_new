# Inside generate_data()
# REMOVE: is_emergency = random.random() < 0.3
# REMOVE: the if/else logic that sets strict keywords based on that flag.

# INSTEAD: Randomly mix them so the AI has to do the work.
all_templates = [
    "OMG did anyone else feel that shaking?", # Noise
    "Fire reported at {location}!", # Critical
    "Just having coffee at {location}.", # Noise
    "Need help, building collapsed near {location}!", # Critical
    "Traffic is terrible today.", # Noise
]

template = random.choice(all_templates)
location_name = random.choice(LOCAL_PLACES)
message = template.format(location=location_name)

# Append specific keywords to make it harder/easier for AI
if random.random() < 0.2: 
    message = "EMERGENCY: " + message

data = {
    'timestamp': datetime.datetime.now().isoformat(),
    'message': message,
    'location': f"{location_name}, Telangana, India"
}
# Write this 'data' to 'raw_stream.csv'