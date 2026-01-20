import random

cards = {
    'あ': 'a',
    'い': 'i',
    'う': 'u',
    'え': 'e',
    'お':'o' 
    }

cards_bagunçados = (list(cards))
random.shuffle(cards_bagunçados)

for c in cards_bagunçados:
    
    print(f"Card sorteado: {c}")

    while True:
        resposta_certa = cards[c]
        resposta_usuario = str(input("resposta: "))
                
        if resposta_usuario == resposta_certa:
            print("Acertou!")
            break
        else:
            print("Resposta errada!")

print("Fim!")