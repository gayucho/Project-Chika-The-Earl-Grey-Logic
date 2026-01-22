import flet as ft
import random
import time
from data import deck_kanas, deck_personagens, mapa_sprites

def main(page: ft.Page):
    page.title = "Project Chika: The Earl Grey Logic"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 550
    page.window_height = 400
    page.bgcolor = "#1a1a1a"

    page.padding = 20

    page.fonts ={
        "Pixel-Jrpg": "Fontes/DotGothic16-Regular.ttf"
    }



    player_ibuki = ft.Audio(src="Ibuki_sounds/som_correto1.5.mp3", autoplay=False)
    page.overlay.append(player_ibuki)

    player_voz_ibuki = ft.Audio(src="Sons/ibuki-mioda.mp3", autoplay=False)
    page.overlay.append(player_voz_ibuki)

    player_monokuma = ft.Audio(src="Sons/daahahahahaha.mp3", autoplay=False)
    page.overlay.append(player_monokuma)
    


    jogo = {
        "deck_atual": deck_kanas,
        "lista_bagunçada": [],
        "carta_atual": None,
        "fonte_atual": "Pixel-jrpg",
        "streak": 0,
        "indice": 0
    }

    def iniciar_jogo():
        jogo["lista_bagunçada"] = list(jogo["deck_atual"])
        random.shuffle(jogo["lista_bagunçada"])

        jogo["carta_atual"] = jogo["lista_bagunçada"][0]
        jogo["indice"] = 0
        jogo["streak"] = 0

        texto_kana.value = jogo["carta_atual"]

        texto_streak.value = "COMBO: 0"
        texto_streak.color = "gray"
        texto_streak.opacity = 0.5
        usami.visible = False

        feedback.value = ""
        feedback.spans = []
        entrada.value = ""
        entrada.focus()

        if len(jogo["carta_atual"]) > 1:
            texto_kana.size = 50
        else:
            texto_kana.size = 100

        page.update()


    def trocar_deck(e):
        escolha_deck = e.control.text
        
        if escolha_deck == "Kanas":
            jogo["deck_atual"] = deck_kanas
        else:
            jogo["deck_atual"] = deck_personagens

        iniciar_jogo()

        page.update()



    texto_streak = ft.Text(
        value= "COMBO: 0",
        size=15,
        weight='bold',
        color='gray',
        font_family="Pixel-jrpg",
        opacity=0.5
    )

    usami = ft.Container(
        width=30,
        height=30,
        bgcolor="transparent",
        visible=False,
        content= ft.Image(src="Sprites/Usami.webp", fit=ft.ImageFit.CONTAIN)
    )

    monokuma = ft.Container(
        width=150,
        height=150,
        bgcolor="transparent",
        visible=False,
        content= ft.Image(src="Sprites/Monokuma_angry.png", fit=ft.ImageFit.CONTAIN)
    )

    sprite = ft.Container(
        width=150,
        height=150,
        bgcolor="transparent",
        visible=False,
        content=None

    )

    texto_kana = ft.Text( 
        value=jogo['carta_atual'],
        size=100,
        weight="bold",
        color='green',
        font_family="Pixel-jrpg"
    )

    entrada = ft.TextField(
        label="Digite a resposta...." ,
        width=300,
        text_align="center",
        border_color="purple",
            
            text_style=ft.TextStyle(font_family="Pixel-jrpg", size=20),

            label_style=ft.TextStyle(font_family="Pixel-jrpg")
        )

    menu_decks = ft.PopupMenuButton(
        content=ft.Container(
            width=35,
            height=35,
            bgcolor="#222222",
            border_radius=5,
            
            content=ft.Image(
               src="Sprites/mono_icon.png",
                width=50,
                height=50,
                fit=ft.ImageFit.CONTAIN,
            ),
            alignment=ft.alignment.center,
            ),

            tooltip="Alterar deck",

            items=[
            ft.PopupMenuItem(text="Kanas", on_click=trocar_deck),
            ft.PopupMenuItem(text="Personagens", on_click=trocar_deck),
        ]
            )

    feedback = ft.Text( 
        value="",
        color="red",
        size=20,
        font_family="Pixel-jrpg"
    )


    

    def verificar_resposta(e):
        resposta_certa = jogo["deck_atual"][jogo["carta_atual"]]
        resposta_usuario = entrada.value.lower().strip()

        player_tocado = None
                    
        if resposta_usuario == resposta_certa:
            
            if jogo["deck_atual"] == deck_personagens:
                personagem_atual = jogo["carta_atual"]
                caminho_personagem = mapa_sprites.get(personagem_atual)

                sprite.content = ft.Image(src=caminho_personagem,fit=ft.ImageFit.CONTAIN)
                
                if resposta_certa == 'mioda ibuki':
                    player_tocado = player_voz_ibuki.play()

                else:
                  player_tocado = player_ibuki.play()  

            else:
                sprite.content = ft.Image(src="Sprites/Ibuki_Mioda_Halfbody_Sprite_29.webp", fit=ft.ImageFit.CONTAIN)
                player_tocado = player_ibuki.play()
            
            
            sprite.visible = True



            player_tocado

            feedback.spans = []
            feedback.value = "Acertou! Meus parabéns!"
            feedback.color = "green"

            page.update()

            time.sleep(2)

                        
            jogo['indice'] = (jogo['indice'] + 1) % len(jogo["lista_bagunçada"])
            nova_carta = jogo["lista_bagunçada"][jogo['indice']]
            jogo['carta_atual'] = nova_carta
            texto_kana.value = nova_carta
            
            jogo["streak"] += 1
            texto_streak.value = f"COMBO: {jogo['streak']}"
            
            if jogo["streak"] >= 2:
                texto_streak.color = "#EE9907"
                texto_streak.opacity = 1.0
                usami.visible = True
                page.update()


            sprite.content = None
            sprite.visible = False
            feedback.value = ""
            entrada.value = ""
            entrada.focus()

            page.update()

        else:

            texto_kana.visible = False
            monokuma.visible = True
            player_monokuma.play()

            feedback.spans = []
            feedback.value = f"Hora da punição! PuHuhuhu"
            feedback.color = "pink"
            page.update()
            
            time.sleep(2)


            sprite.visible = False

            jogo['streak'] = 0
            texto_streak.value = "COMBO: 0"
            texto_streak.color = "gray"
            texto_streak.opacity = 0.5
            usami.visible = False

            monokuma.visible = False
            texto_kana.visible = True

            feedback.value = ""
            feedback.spans = [
                ft.TextSpan(
                    "Errou feio, a resposta é: ",
                    ft.TextStyle(color="red")
                ),
                ft.TextSpan(
                    f"{resposta_certa.upper()}",
                    ft.TextStyle(color="#8ac3d1", weight="bold", size=22, font_family="Pixel-jrpg")
                )
            ]


            entrada.value = ""
            entrada.focus()
            page.update()

    
    entrada.on_submit = verificar_resposta


    grupo_direita = ft.Row(controls=[texto_streak, usami])

    head = ft.Row(
        controls=[menu_decks, grupo_direita],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER
    )

    body = ft.Column(
        controls=[
            ft.Row(
                controls=[texto_kana, sprite, monokuma],
                alignment=ft.MainAxisAlignment.CENTER
                ),
                entrada,
                feedback
                ],
                
                alignment=ft.MainAxisAlignment.END,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
    
    
    page.add(head, body)


    
        





    iniciar_jogo()


ft.app(target=main, assets_dir="Assets")
