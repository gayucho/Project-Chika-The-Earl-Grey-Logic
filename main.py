import flet as ft
import random
import time
from data import deck_hiraganas, deck_katakanas, deck_personagens, mapa_sprites

def main(page: ft.Page):
    page.title = "Project Chika: The Earl Grey Logic"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.icon = "Sprites/icone.ico"
    page.window.width = 550
    page.window.height = 400
    page.bgcolor = "#1a1a1a"

    page.padding = 20

    page.fonts ={
        "Pixel-Jrpg": "Fontes/DotGothic16-Regular.ttf",
    }



    player_ibuki = ft.Audio(src="Ibuki_sounds/som_correto1.5.mp3", autoplay=False)
    page.overlay.append(player_ibuki)

    player_voz_ibuki = ft.Audio(src="Sons/ibuki-mioda.mp3", autoplay=False)
    page.overlay.append(player_voz_ibuki)

    player_monokuma = ft.Audio(src="Sons/daahahahahaha.mp3", autoplay=False)
    page.overlay.append(player_monokuma)

    player_monokuma_final = ft.Audio(src="Sons/audiodepair.ogg", autoplay=False)
    page.overlay.append(player_monokuma_final)

    player_chiaki_final = ft.Audio(src="Sons/MOSHI-MOSHI.ogg", autoplay=False)
    page.overlay.append(player_chiaki_final)

    player_chiaki_bravinha = ft.Audio(src="Sons/chiaki_bravinha.mp3", autoplay=False) #ALERTA DE FOFURA EXTREMA
    page.overlay.append(player_chiaki_bravinha)

    player_mikan_final = ft.Audio(src="Sons/audiohope.ogg", autoplay=False)
    page.overlay.append(player_mikan_final)

    bgm = ft.Audio(src="BGM/Beautiful Lie (Full).mp3", autoplay=True, volume=0.25, release_mode=ft.audio.ReleaseMode.LOOP,)
    page.overlay.append(bgm)
    


    jogo = {
        "deck_atual": deck_hiraganas,
        "lista_bagunçada": [],
        "carta_atual": None,
        "fonte_atual": "Pixel-jrpg",
        "streak": 0,
        "indice": 0,
        "respondidos": 0.0,
        "erros": 0
    }

    def iniciar_jogo():
        page.clean()

        page.add(head, body)

        jogo["lista_bagunçada"] = list(jogo["deck_atual"])
        random.shuffle(jogo["lista_bagunçada"])

        jogo["carta_atual"] = jogo["lista_bagunçada"][0]
        jogo["indice"] = 0
        jogo["streak"] = 0
        jogo["respondidos"] = 0
        jogo["erros"] = 0

        barra_progresso.value = 0.0
        barra_progresso.update()

        texto_kana.value = jogo["carta_atual"]
        sprite.visible = False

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
        
        if escolha_deck == "Hiraganas":
            jogo["deck_atual"] = deck_hiraganas

        elif escolha_deck == "katakanas":
            jogo["deck_atual"] = deck_katakanas

        else:
            jogo["deck_atual"] = deck_personagens


        iniciar_jogo()

        page.update()

    def mute(e):

        if bgm.volume == 0.25:
            bgm.volume = 0
        else:
            bgm.volume = 0.25

        bgm.update()



    barra_progresso = ft.ProgressBar(
        width=275,
        height=10,
        color="#F225AA",
        value=0
    )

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
    
    mute_bgm = ft.ElevatedButton(
        width=35,
        height=35,
        content=ft.Image(src="2.0 assets beta/43125-astolfoshake.gif"), 
        on_click=mute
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
            ft.PopupMenuItem(text="Hiraganas", on_click=trocar_deck),
            ft.PopupMenuItem(text="katakanas", on_click=trocar_deck),
            ft.PopupMenuItem(text="Personagens", on_click=trocar_deck),
            
        ]
            )

    feedback = ft.Text( 
        value="",
        color="red",
        size=20,
        font_family="Pixel-jrpg"
    )

    def tela_final():
        page.clean()
        page.padding = 0

        hope_despair = ft.Container(
            width=500,
            height=500,
            bgcolor="transparent",
            visible=True,
            content=None,
            expand=True
        )

        def botao_restart_funcao(e):
            page.padding = 20
            iniciar_jogo()


        botao_restart = ft.Container(ft.ElevatedButton(
            "Reiniciar o despair!",
            on_click=botao_restart_funcao,
            height=32,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=2),
                color= ft.colors.WHITE,
                bgcolor="#ff00ff",
                text_style=ft.TextStyle(size=18, font_family="Pixel-jrpg")
            )),
            padding=10) 

        texto_final =ft.Text(
            value="",
            color="white",
            size=30,
            font_family="Pixel-jrpg",
            text_align=ft.TextAlign.LEFT
        )

        caixa_final = ft.Container(
            content=texto_final,
            border=ft.border.only(top=ft.border.BorderSide(1, "white")),
            bgcolor="#CC000000",
            width=float("inf"),
            padding=20,
            )

        
        if jogo['erros'] == 0:
            hope_despair.content = ft.Image(src="Sprites/Mikan_Tsumiki_3.png", fit=ft.ImageFit.CONTAIN)
            texto_final.value = "M-me perdoe! E-eu fiquei olhando tanto que achei que i-ia atrapalhar... Mas v-você foi p-perfeito! P-posso cuidar de você agora?"
            texto_final.size = 22
            player_mikan_final.play()

        elif jogo['erros'] <= 10:
            hope_despair.content = ft.Image(src="Sprites/Chiaki_Nanami_3.png", fit=ft.ImageFit.CONTAIN)
            texto_final.value = "Vc foi o melhor, continue assim :3!"
            player_chiaki_final.play()

        else:
            hope_despair.content = ft.Image(src="Sprites/monokuma_despair.png", fit=ft.ImageFit.CONTAIN)
            texto_final.value = "Parabéns, Ultimate combo breaker!"
            player_monokuma_final.play()
    

        head_final = ft.Row(
            controls=[botao_restart],
            alignment=ft.MainAxisAlignment.END,
        )

        body_final = ft.Stack(
            controls=[hope_despair, caixa_final],
            alignment=ft.alignment.bottom_center,
            expand=True,
        )

        page.add(head_final, body_final)
        page.update()




        
    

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
                sprite.content = ft.Image(src="Sprites/Ibuki_Mioda_Halfbody_Sprite_29.png", fit=ft.ImageFit.CONTAIN)
                player_tocado = player_ibuki.play()
            
            
            sprite.visible = True


            jogo['respondidos'] += 1
            progresso_atual = jogo['respondidos'] / len(jogo["lista_bagunçada"])
            barra_progresso.value = progresso_atual
            barra_progresso.update()


            player_tocado

            feedback.spans = []
            feedback.value = "Acertou! Meus parabéns!"
            feedback.color = "green"

            page.update()

            time.sleep(1.25)



            jogo["streak"] += 1
            texto_streak.value = f"COMBO: {jogo['streak']}"
            
            if jogo["streak"] >= 2:
                texto_streak.color = "#EE9907"
                texto_streak.opacity = 1.0
                usami.visible = True
                page.update()


            if jogo['respondidos'] == len(jogo["lista_bagunçada"]):
                tela_final()
                return



            jogo['indice'] = (jogo['indice'] + 1) % len(jogo["lista_bagunçada"])

            nova_carta = jogo["lista_bagunçada"][jogo['indice']]
            jogo['carta_atual'] = nova_carta
            texto_kana.value = nova_carta


            


            sprite.content = None
            sprite.visible = False
            feedback.value = ""
            entrada.value = ""
            entrada.focus()

            page.update()
        
        elif resposta_usuario == "":
            feedback.spans = []

            sprite.content = ft.Image(src="Sprites/Chiaki_Nanami 2.png", fit=ft.ImageFit.CONTAIN)
            feedback.value = "Não vai chutar nada?" #Talvez: "Ei, vc não vai jogar sério?"
            feedback.color = "#8ac3d1"
            sprite.visible = True
            player_chiaki_bravinha.play()

            page.update()
            time.sleep(2)

            sprite.visible = False
            feedback.value = ""
            entrada.focus()
            page.update()

            return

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

            jogo['erros'] += 1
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
        controls=[menu_decks, mute_bgm, barra_progresso, grupo_direita],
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
    


    
        





    iniciar_jogo()


ft.app(target=main, assets_dir="Assets")
