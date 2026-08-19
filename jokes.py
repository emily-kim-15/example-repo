import random

jokes = ["What do you say when you see a lot of bees?" + "\n"  "Can you bee-live it?",
        "What do you say to a fake beetroot?" + "\n" "To beet-true-root to yourself.", 
        "What does the cow say when you're in the way?" + "\n"  "To Mooooooove!",
        "Why did the chicken cross the road?" + "\n" "To get to the other side!",
        "Why did the rabbit skip school?" + "\n" "Because they had a bad hare day."]

random.shuffle(jokes)

random_joke = jokes[0]

print(random_joke)