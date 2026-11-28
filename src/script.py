"""Narration script. Each entry: (shot_id, subtitle_text, pause_after_seconds).
Each entry is synthesized separately so subtitles are frame-accurate.
Consecutive entries with the same shot id share one shot."""

SCRIPT = [
    ("hook",      "What if the boy who dreamed of becoming Hokage...", 0.05),
    ("hook2",     "became the Akatsuki's deadliest weapon?", 0.30),

    ("village",   "In this timeline, Naruto Uzumaki never found his place.", 0.12),
    ("village2",  "Years of cold stares, slammed doors and whispered insults", 0.05),
    ("village2",  "finally broke something inside him.", 0.25),

    ("valley",    "When Sasuke left the village,", 0.05),
    ("council",   "the elders blamed Naruto for failing to bring him back,", 0.05),
    ("cell",      "and the Leaf locked him away like the monster they always feared.", 0.15),
    ("cell2",     "Alone in the dark, the Nine-Tails laughed.", 0.30),

    ("storm",     "Then, on a stormy night, a man with ringed purple eyes appeared at his cell.", 0.15),
    ("pain_eyes", "Pain.", 0.30),
    ("pain_talk", "He didn't offer power. He offered something worse. The truth.", 0.20),
    ("pain_talk2", "This world will never accept you. So help me change it.", 0.20),
    ("hand",      "For the first time in his life, someone was reaching for him, not running from him.", 0.30),

    ("headband",  "Naruto scratched a single line through the Leaf symbol...", 0.08),
    ("cloak",     "and put on the black cloak with red clouds.", 0.30),

    ("rain",      "For three years, he trained in the Hidden Rain,", 0.05),
    ("rain2",     "until the storm itself seemed to bow to him.", 0.12),
    ("konan",     "Konan taught him patience.", 0.05),
    ("itachi",    "Itachi taught him the cost of every choice.", 0.15),
    ("kurama",    "And deep inside, Naruto did what no jinchuriki had ever done.", 0.08),
    ("kurama2",   "He made a deal with Kurama.", 0.25),

    ("power",     "Fox and host became one.", 0.08),
    ("power2",    "His Rasengan turned black and crimson, a Tailed Beast Bomb in the palm of his hand.", 0.15),
    ("pain_nod",  "Even Pain admitted it. The student had surpassed the god.", 0.30),

    ("kakashi",   "Back in Konoha, Kakashi stared at the bingo book.", 0.08),
    ("kakashi2",  "I failed him, he whispered. Not once. Every single day.", 0.30),

    ("sasuke",    "And Sasuke? When he learned Naruto now wore his brother's cloak,", 0.05),
    ("sasuke2",   "his Sharingan burned.", 0.25),

    ("twist",     "But here's the twist nobody saw coming.", 0.12),
    ("twist2",    "Naruto never joined the Akatsuki to end the world.", 0.08),
    ("tobi",      "He joined to destroy the man pulling its strings. Tobi.", 0.30),

    ("war",       "When the Fourth Great Ninja War exploded,", 0.05),
    ("war2",      "five nations braced for the Nine-Tails to strike first.", 0.10),
    ("war3",      "Instead, the Akatsuki turned on its own masked leader.", 0.15),
    ("shinra",    "Pain's Shinra Tensei shattered the White Zetsu army.", 0.08),
    ("mask",      "And Naruto ripped the mask from Obito's face, in front of the entire battlefield.", 0.30),

    ("madara",    "Then the real enemy rose. Madara Uchiha.", 0.10),
    ("madara2",   "And for the first time, Naruto was outmatched.", 0.10),
    ("madara3",   "Madara began tearing Kurama's chakra out of him, inch by inch.", 0.25),

    ("arrive",    "Black lightning split the sky. Sasuke.", 0.10),
    ("arrive2",   "And beside him, a silver-haired jonin with one red eye. Kakashi.", 0.15),
    ("team7",     "Team Seven. Together again, on opposite sides of the cloak.", 0.25),

    ("combo",     "Chidori and Rasengan fused into a single strike,", 0.05),
    ("combo2",    "Lightning and wind. Leaf and Akatsuki.", 0.08),
    ("combo3",    "The blast drove Madara deep into the earth.", 0.30),

    ("ending",    "When the dust settled, the world didn't know whether to arrest him, or kneel.", 0.12),
    ("ending_k",  "Kakashi finally said the words he owed him for years. Welcome home.", 0.25),
    ("ending2",   "Naruto just smiled. Believe it. I'm changing this world... my way.", 0.30),

    ("outro",     "Would Akatsuki Naruto have saved the ninja world? Tell me in the comments,", 0.05),
    ("outro",     "and subscribe for more What If stories.", 0.0),
]

# Custom IPA for Japanese names (anime-dub style American pronunciation).
NAMES = {
    "Naruto": "nˈɑːɹuːtˌoʊ",
    "Naruto's": "nˈɑːɹuːtˌoʊz",
    "Uzumaki": "ˌuːzuːmˈɑːki",
    "Akatsuki": "ˌɑːkɑːtsˈuːki",
    "Akatsuki's": "ˌɑːkɑːtsˈuːkiz",
    "Hokage": "hoʊkˈɑːɡeɪ",
    "Konoha": "kˈoʊnoʊhˌɑː",
    "Sasuke": "sˈɑːskeɪ",
    "Kakashi": "kɑːkˈɑːʃi",
    "Itachi": "iːtˈɑːtʃi",
    "Konan": "kˈoʊnɑːn",
    "Kurama": "kuːɹˈɑːmɑː",
    "jinchuriki": "dʒˌɪntʃuːɹˈiːki",
    "Rasengan": "ɹˈɑːsɛŋɡˌɑːn",
    "Sharingan": "ʃˈɑːɹiːnɡˌɑːn",
    "Tobi": "tˈoʊbi",
    "Shinra": "ʃˈɪnɹɑː",
    "Tensei": "tˈɛnseɪ",
    "Zetsu": "zˈɛtsuː",
    "Obito's": "oʊbˈiːtoʊz",
    "Madara": "mɑːdˈɑːɹɑː",
    "Kurama's": "kuːɹˈɑːmɑːz",
    "Uchiha": "uːtʃˈiːhɑː",
    "Chidori": "tʃiːdˈoʊɹi",
    "jonin": "dʒˈoʊnɪn",
}
