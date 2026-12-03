CONDITIONS = {
    "East Coast fever": {
        "animals": ["cattle"],
        "signs": ["swollen lymph nodes", "high fever", "loss of appetite", "difficulty breathing", "ticks"],
        "urgency": "vet_now",
        "en": "Signs match East Coast fever, a tick-borne disease that can kill quickly. Call a vet today. Separate the sick animal and do not give medicine without the vet's advice.",
        "sw": "Dalili zinafanana na homa ya pwani ya mashariki, ugonjwa unaoenezwa na kupe na unaoweza kuua haraka. Muite daktari wa mifugo leo. Mtenge mnyama mgonjwa na usimpe dawa bila ushauri wa daktari.",
    },
    "Foot-and-mouth disease": {
        "animals": ["cattle", "goat"],
        "signs": ["blisters in mouth", "blisters on feet", "drooling", "limping", "fever"],
        "urgency": "vet_now",
        "en": "Signs match foot-and-mouth disease, which spreads very fast and must be reported. Isolate the animal, do not move animals or share equipment, and call your veterinary officer immediately.",
        "sw": "Dalili zinafanana na ugonjwa wa miguu na midomo, unaoenea haraka sana na lazima uripotiwe. Mtenge mnyama, usihamishe wanyama wala kushiriki vifaa, na umuite afisa wa mifugo mara moja.",
    },
    "Newcastle disease": {
        "animals": ["chicken"],
        "signs": ["twisted neck", "green diarrhea", "gasping", "sudden deaths", "drooping wings"],
        "urgency": "vet_now",
        "en": "Signs match Newcastle disease, which spreads fast in flocks. Separate sick birds, keep visitors away, and call a vet or extension officer today.",
        "sw": "Dalili zinafanana na ugonjwa wa kideri, unaoenea haraka kwenye kuku. Watenge kuku wagonjwa, zuia wageni, na umuite daktari wa mifugo au afisa ugani leo.",
    },
    "Mastitis": {
        "animals": ["cattle", "goat"],
        "signs": ["swollen udder", "hot udder", "clots in milk", "watery milk", "reduced milk"],
        "urgency": "vet_soon",
        "en": "Signs match mastitis, an infection of the udder. Milk the animal gently, keep the milking area clean, and see a vet within a day or two. Do not drink or sell the milk until advised.",
        "sw": "Dalili zinafanana na ugonjwa wa kiwele (mastitis), maambukizi ya kiwele. Kamua kwa upole, weka mahali pa kukamulia pasafi, na umwone daktari wa mifugo ndani ya siku moja au mbili. Usinywe wala kuuza maziwa hadi upate ushauri.",
    },
    "Worm infestation": {
        "animals": ["cattle", "goat", "sheep"],
        "signs": ["weight loss", "pale eyelids", "diarrhea", "rough coat", "swelling under jaw"],
        "urgency": "vet_soon",
        "en": "Signs may point to worms. Ask a vet or agrovet for the right dewormer and dose for your animal's weight. Pale eyelids and swelling under the jaw mean it is getting serious.",
        "sw": "Dalili zinaweza kuashiria minyoo. Muulize daktari wa mifugo au muuzaji wa pembejeo dawa sahihi ya minyoo na kipimo kulingana na uzito wa mnyama. Kope zilizopauka na uvimbe chini ya taya ni dalili kuwa hali inazidi.",
    },
}

RED_FLAGS = [
    "cannot stand",
    "convulsions",
    "bleeding from nose or mouth",
    "sudden death",
    "difficulty breathing",
    "not eating for two days",
]

DEFAULT_ADVICE = {
    "en": "I cannot tell what is wrong from these signs. Keep the animal comfortable with clean water and shade, and ask a vet or extension officer to examine it.",
    "sw": "Siwezi kujua tatizo ni nini kutokana na dalili hizi. Mpe mnyama maji safi na kivuli, na umwombe daktari wa mifugo au afisa ugani amchunguze.",
}