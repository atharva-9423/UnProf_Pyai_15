DOCUMENT_CHUNKS = [
    # AI & Machine Learning (10 chunks)
    {"id": 1, "source": "ai_basics.txt", "text": "Artificial intelligence is the simulation of human intelligence by machines, enabling them to learn, reason, and make decisions."},
    {"id": 2, "source": "ai_basics.txt", "text": "Machine learning is a subset of AI where systems learn patterns from data instead of being explicitly programmed with rules."},
    {"id": 3, "source": "ai_basics.txt", "text": "Deep learning uses neural networks with many layers to automatically extract features from raw data like images and text."},
    {"id": 4, "source": "nlp_intro.txt", "text": "Natural language processing enables computers to understand, interpret, and generate human language in a meaningful way."},
    {"id": 5, "source": "nlp_intro.txt", "text": "Tokenization is the process of breaking text into smaller units such as words or subwords before further processing."},
    {"id": 6, "source": "nlp_intro.txt", "text": "Word embeddings represent words as dense numerical vectors that capture semantic relationships between them."},
    {"id": 7, "source": "rag_systems.txt", "text": "Retrieval Augmented Generation combines a search step with a language model to answer questions using external knowledge."},
    {"id": 8, "source": "rag_systems.txt", "text": "A vector database stores embeddings and allows fast similarity search to find the most relevant pieces of information."},
    {"id": 9, "source": "rag_systems.txt", "text": "Chunking splits large documents into smaller pieces so they can be embedded and retrieved efficiently by an AI system."},
    {"id": 10, "source": "chatbots.txt", "text": "Modern AI chatbots use large language models trained on massive text datasets to generate human-like conversational responses."},

    # Cooking & Food (8 chunks)
    {"id": 11, "source": "cooking_tips.txt", "text": "Searing meat at high heat before slow cooking helps develop a rich, caramelized flavor known as the Maillard reaction."},
    {"id": 12, "source": "cooking_tips.txt", "text": "Resting meat after cooking allows the juices to redistribute evenly, resulting in a more tender and flavorful bite."},
    {"id": 13, "source": "baking_guide.txt", "text": "Proper measuring of flour is critical in baking, since too much flour makes bread dense and dry instead of light and fluffy."},
    {"id": 14, "source": "baking_guide.txt", "text": "Yeast needs warm water and sugar to activate properly, producing carbon dioxide that makes bread dough rise."},
    {"id": 15, "source": "italian_cuisine.txt", "text": "Authentic Italian pasta is traditionally cooked al dente, meaning it retains a slight firmness when bitten."},
    {"id": 16, "source": "italian_cuisine.txt", "text": "A good tomato sauce starts with high quality San Marzano tomatoes, garlic, olive oil, and fresh basil leaves."},
    {"id": 17, "source": "healthy_eating.txt", "text": "A balanced diet includes a mix of proteins, whole grains, healthy fats, and plenty of fresh fruits and vegetables."},
    {"id": 18, "source": "healthy_eating.txt", "text": "Staying properly hydrated throughout the day supports digestion, energy levels, and overall bodily function."},

    # Sports (8 chunks)
    {"id": 19, "source": "cricket_rules.txt", "text": "In cricket, a batsman is given out if the ball is caught by a fielder before it touches the ground."},
    {"id": 20, "source": "cricket_rules.txt", "text": "The Cricket World Cup is held every four years and features national teams competing for the championship trophy."},
    {"id": 21, "source": "football_basics.txt", "text": "A football match consists of two 45 minute halves, with teams trying to score more goals than their opponent."},
    {"id": 22, "source": "football_basics.txt", "text": "The offside rule prevents attacking players from gaining an unfair advantage by staying too far forward."},
    {"id": 23, "source": "basketball_guide.txt", "text": "A basketball game is played between two teams of five players each, with points scored by shooting the ball through a hoop."},
    {"id": 24, "source": "basketball_guide.txt", "text": "The three point line marks the distance beyond which a successful shot is worth three points instead of two."},
    {"id": 25, "source": "athlete_training.txt", "text": "Professional athletes follow structured training programs combining strength conditioning, cardio, and recovery periods."},
    {"id": 26, "source": "athlete_training.txt", "text": "Proper warm up routines reduce the risk of injury by increasing blood flow and preparing muscles for intense activity."},

    # Finance & Business (8 chunks)
    {"id": 27, "source": "startup_basics.txt", "text": "Every startup needs a clear business model explaining how it creates value and generates revenue from customers."},
    {"id": 28, "source": "startup_basics.txt", "text": "Founders often seek venture capital funding to scale their startup quickly and capture market share early on."},
    {"id": 29, "source": "personal_finance.txt", "text": "Building an emergency fund covering three to six months of expenses provides a financial safety net during hard times."},
    {"id": 30, "source": "personal_finance.txt", "text": "Compound interest allows investments to grow faster over time as returns are reinvested and earn additional returns."},
    {"id": 31, "source": "stock_market.txt", "text": "Diversifying a portfolio across different asset classes helps reduce overall investment risk during market downturns."},
    {"id": 32, "source": "stock_market.txt", "text": "A stock market crash occurs when share prices fall sharply across the market, often triggered by economic uncertainty."},
    {"id": 33, "source": "banking_basics.txt", "text": "Central banks adjust interest rates to control inflation and stabilize a country's overall economic growth."},
    {"id": 34, "source": "banking_basics.txt", "text": "Credit scores reflect a person's borrowing history and are used by lenders to assess repayment risk."},

    # Environment & Science (8 chunks)
    {"id": 35, "source": "climate_change.txt", "text": "Climate change refers to long-term shifts in global temperatures caused primarily by human carbon emissions."},
    {"id": 36, "source": "climate_change.txt", "text": "Rising sea levels threaten coastal cities around the world due to melting glaciers and thermal expansion of oceans."},
    {"id": 37, "source": "renewable_energy.txt", "text": "Solar panels convert sunlight directly into electricity using semiconductor materials called photovoltaic cells."},
    {"id": 38, "source": "renewable_energy.txt", "text": "Wind turbines generate clean electricity by converting the kinetic energy of moving air into rotational power."},
    {"id": 39, "source": "space_science.txt", "text": "The James Webb Space Telescope observes infrared light, allowing it to see further into the universe than ever before."},
    {"id": 40, "source": "space_science.txt", "text": "Mars has a thin atmosphere composed mostly of carbon dioxide, making it inhospitable for humans without protection."},
    {"id": 41, "source": "biology_basics.txt", "text": "Photosynthesis allows plants to convert sunlight, water, and carbon dioxide into glucose and oxygen."},
    {"id": 42, "source": "biology_basics.txt", "text": "DNA contains the genetic instructions used in the growth, development, and reproduction of all living organisms."},

    # Travel & Culture (8 chunks)
    {"id": 43, "source": "travel_tips.txt", "text": "Booking flights several weeks in advance often results in significantly lower ticket prices than last minute purchases."},
    {"id": 44, "source": "travel_tips.txt", "text": "Learning a few basic phrases in the local language can greatly improve interactions while traveling abroad."},
    {"id": 45, "source": "world_cultures.txt", "text": "Japanese tea ceremonies emphasize mindfulness, harmony, and respect through a precise and ritualized preparation process."},
    {"id": 46, "source": "world_cultures.txt", "text": "Traditional Indian weddings often span multiple days and include a variety of colorful ceremonies and rituals."},
    {"id": 47, "source": "city_guides.txt", "text": "Public transportation systems in major cities like Tokyo and London are known for their efficiency and reliability."},
    {"id": 48, "source": "city_guides.txt", "text": "Historic architecture in European cities reflects centuries of cultural, religious, and political influence."},
    {"id": 49, "source": "adventure_travel.txt", "text": "Hiking at high altitudes requires gradual acclimatization to avoid altitude sickness caused by lower oxygen levels."},
    {"id": 50, "source": "adventure_travel.txt", "text": "Scuba diving certification courses teach essential safety skills before divers are allowed to explore deeper waters."},
]