
import flet as ft
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from flet import Icons
from flet import *
import flet.fastapi as flet_fastapi
import os
os.environ["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = "--disable-gpu"
from dotenv import load_dotenv
from pathlib import Path

base_path = Path(__file__).parent
load_dotenv(base_path / "assets" / ".env")
caminho_assets = os.path.abspath("assets")

def main(page: ft.Page):
    page.title = 'synon'
    page.window.icon = "synon.ico"

    page.window.width = 800
    page.window.height = 500
    page.window.resizable = False
    page.window.maximizable = False
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.theme_mode = ft.ThemeMode.LIGHT
    COR_FUNDO = "#efe8de"
    COR_TEXTO_ESCURO = "#4A5A46"
    COR_CAIXA = "#A1BC98"
    COR_INPUT = "#DCCFC0"
    COR_ESCURO_HOVER = '#273422'

    page.bgcolor = COR_FUNDO

    chat = ChatGroq(model='llama-3.3-70b-versatile', temperature=0.2)

    loading = False
    async def clickede(e):

        nonlocal current_session

        if inpute.value != '':

            texto_original = inpute.value

            caixa_resposta.content = process_ring
            process_ring.visible = True
            caixa_resposta.scale = 1
            caixa_resposta.height = 80
            caixa_resposta.update()

            nova_sessao = {
                "input": texto_original,
                "respostas": [],
                "index_atual": 0
            }
            sessions.append(nova_sessao)
            current_session = len(sessions) - 1

            adicionar_caixa_salva(nova_sessao)

            page.update()

            template = ChatPromptTemplate.from_messages([
                ("system",
                 """Você é um processador de texto rigoroso focado em sinônimos do idioma inglês. 
     Sua única função é ler a entrada do usuário e retornar a saída exata conforme as regras abaixo.

     REGRA ABSOLUTA: Retorne APENAS o resultado. NENHUMA saudação, NENHUMA explicação, NENHUM texto antes ou depois.

     ATENÇÃO - HISTÓRICO DE RESPOSTAS (NÃO REPITA ESTAS PALAVRAS):
            {historico}

     LÓGICA DE PROCESSAMENTO (Siga em ordem):

     1. SE o texto de entrada NÃO for em inglês:
        Retorne exatamente: Não entendi.

     2. SE o texto de entrada tiver MAIS DE 10 palavras:
        Retorne exatamente: A frase é muito longa.

     3. SE o texto de entrada for uma ÚNICA palavra em inglês:
        Retorne 3 palavras sinônimas em inglês.
        Formato obrigatório (uma por linha):
        palavra1 
        palavra2
        palavra3

     4. SE o texto de entrada for uma frase em inglês (de 2 a 10 palavras):
        Retorne 3 frases em inglês com o mesmo significado da original.
        Formato obrigatório (uma por linha):
        frase1
        frase2
        frase3
     """) ,("human", "{ia_fazer}")])
            chain = template | chat
            resposta = await chain.ainvoke({'ia_fazer': texto_original, 'historico': ''})
            print(resposta)

            sessions[current_session]["respostas"].append(resposta.content)



            awnser.controls.insert(0, ft.Text(resposta.content, text_align=ft.TextAlign.CENTER, size=18))

            print(awnser.controls[0].value)
            inpute.value = ''

            process_ring.visible = False
            btn_more.visible = True
            caixa_resposta.height = None

            if len(listView_salvos.controls) >= 4:
                listView_salvos.scroll = ft.ScrollMode.ALWAYS
                listView_salvos.alignment = ft.MainAxisAlignment.START
                page.update()

            update_carousel()
            page.update()

        else:
            print('AAAAAAAAAAA')

    async def clicked_more(e):
        if current_session == -1:
            return

        sessao = sessions[current_session]
        historico_formatado = "\n".join(f"- {s}" for s in sessao["respostas"])
        template = ChatPromptTemplate.from_messages([
            ("system",
             """Você é um processador de texto rigoroso focado em sinônimos do idioma inglês. 
 Sua única função agora é fornecer MAIS opções, focando em vocabulário alternativo.

 REGRA ABSOLUTA: Retorne APENAS o resultado. NENHUMA saudação, NENHUMA explicação, NENHUM texto antes ou depois.

 ATENÇÃO - HISTÓRICO DE RESPOSTAS (NÃO REPITA ESTAS PALAVRAS):
{historico}

 LÓGICA DE PROCESSAMENTO (Siga em ordem):

 1. SE o texto de entrada NÃO for em inglês:
    Retorne exatamente: Não entendi.

 2. SE o texto de entrada tiver MAIS DE 10 palavras:
    Retorne exatamente: A frase é muito longa.

 3. SE o texto de entrada for uma ÚNICA palavra em inglês:
    Retorne 3 NOVAS palavras sinônimas em inglês, garantindo que sejam diferentes das 3 mais óbvias/comuns.
    Formato obrigatório (uma por linha):
    nova_palavra1
    nova_palavra2
    nova_palavra3

 4. SE o texto de entrada for uma frase em inglês (de 2 a 10 palavras):
    Retorne 3 NOVAS frases em inglês com o mesmo significado da original, utilizando estruturas gramaticais ou vocabulários diferentes das mais comuns.
    Formato obrigatório (uma por linha):
    nova_frase1
    nova_frase2
    nova_frase3
 """)
            , ("human", "{ia_fazer}")])

        chain = template | chat
        resposta = await chain.ainvoke({'ia_fazer': sessao["input"], 'historico': historico_formatado})

        sessao["respostas"].append(resposta.content)
        sessao["index_atual"] = len(sessao["respostas"]) - 1

        update_carousel()

    #         if len(awnser_list) < 2:
    #             caixa_resposta_old.scale = 1
    #             chain = template | chat
    #             resposta = await chain.ainvoke({'ia_fazer': inpute_obj.value,
    #                                             'historico':historico_formatado})
    #             print(resposta)
    #             texto_historico = "\n\n".join(awnser_list)
    #             awnser_old.controls.append(ft.Text(texto_historico))
    #             awnser.controls.clear()
    #
    #             awnser.controls.insert(0, ft.Text(resposta.content, text_align=ft.TextAlign.CENTER,size=18))
    #             awnser_list.append(resposta.content)
    #
    #             caixa_resposta.visible = True
    #
    #             page.update()
    #
    #         elif len(awnser_list) >= 2:
    #             chain = template | chat
    #             resposta = await chain.ainvoke({'ia_fazer': inpute_obj.value,
    #                                             'historico': historico_formatado})
    #
    #
    # #PAREI AQUI NESSA MERDA, O PROBLEMA QUE ESTOU ENFRENTANDO É QUE A PARTIR DA TERCEIRA GERACAO DE TEXTO, A IA COMEÇA A REPETIR TODOS OS TEXTOS, TAMBEM PRECISO MELHORAR O SISTEMA DE
    # #BOOKING, TENTANDO USAR INDEX DE LISTAS
    #             print(resposta)
    #             awnser_old.controls.clear()
    #             texto_historico = awnser.controls[0].value
    #             print(texto_historico)
    #             awnser_old.controls.append(ft.Text(texto_historico))
    #             awnser.controls.clear()
    #             awnser.controls.insert(0, ft.Text(awnser_list[-1], text_align=ft.TextAlign.CENTER, size=18))
    #
    #
    #
    #             caixa_resposta.visible = True
    #             awnser_list.append(resposta.content)
    #             index_atual = len(awnser_list) - 1
    #             update_carousel()
    #             page.update()
    #

    awnser = ft.Column(spacing=10, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    sessions = []
    current_session = -1

    inpute = ft.TextField(
        text_align=ft.TextAlign.LEFT,
        width=400,
        autofocus=True,
        border_width=2,
        cursor_width=5,
        cursor_radius=1,
        multiline=True,
        shift_enter=True,
        on_submit=clickede,
        bgcolor=COR_INPUT,
        color=COR_TEXTO_ESCURO,
        border_color=COR_TEXTO_ESCURO,
        cursor_color=COR_TEXTO_ESCURO,
        text_style=ft.TextStyle(weight=ft.FontWeight.BOLD)
    )

    btn = ft.TextButton(
        'click on da',
        on_click=clickede,
        style=ft.ButtonStyle(
            color=COR_FUNDO,
            bgcolor={
                ft.ControlState.DEFAULT: COR_TEXTO_ESCURO,
                ft.ControlState.HOVERED: COR_ESCURO_HOVER,
            }
        )
    )
    btn_more = ft.TextButton(
        'click for more',
        on_click=clicked_more,
        visible=False,
        style=ft.ButtonStyle(
            color=COR_FUNDO,
            bgcolor={
                ft.ControlState.DEFAULT: COR_TEXTO_ESCURO,
                ft.ControlState.HOVERED: COR_ESCURO_HOVER,
            }
        )
    )

    process_ring = ft.ProgressRing(visible=False)

    def update_carousel():
        if current_session == -1:
            caixa_resposta_old.visible = False
            caixa_resposta_new.visible = False
            caixa_resposta.visible = True
            page.update()
            return

        sessao = sessions[current_session]
        idx_base = sessao["index_atual"]

        for box, offset in zip(boxes, offsets):

            idx = idx_base + offset

            if 0 <= idx < len(sessao["respostas"]):
                # O índice existe! Vamos preencher e mostrar a caixa.
                texto = sessao["respostas"][idx]

                # Joga o texto direto no content da caixa

                box.visible = True
                if offset == -1:
                    box.content = ft.Text(texto, text_align=ft.TextAlign.LEFT, size=18, color=COR_TEXTO_ESCURO,
                                          weight=ft.FontWeight.BOLD)
                    box.scale = 0.7
                elif offset == 1:
                    box.content = ft.Text(texto, text_align=ft.TextAlign.RIGHT, size=18, color=COR_TEXTO_ESCURO,
                                          weight=ft.FontWeight.BOLD)
                    box.scale = 0.7
                elif offset == 0:
                    box.content = ft.Text(texto, text_align=ft.TextAlign.CENTER, size=18, color=COR_TEXTO_ESCURO,
                                          weight=ft.FontWeight.BOLD)
                    box.scale = 1

            else:
                # O índice não existe (ex: não há histórico pra trás)
                box.visible = False
                box.scale = 0

            page.update()

    def voltar_carousel(e):
        if current_session == -1:
            return
        sessao = sessions[current_session]

        if sessao['index_atual'] > 0:
            sessao['index_atual'] -= 1
            update_carousel()

    def avancar_carousel(e):
        if current_session == -1:
            return
        sessao = sessions[current_session]

        if sessao['index_atual'] < len(sessao['respostas']) - 1:
            sessao['index_atual'] += 1
            update_carousel()

    caixa_resposta = ft.Container(
        bgcolor=COR_CAIXA,
        animate=ft.Animation(duration=400, curve=ft.AnimationCurve.EASE_OUT),
        alignment=Alignment.CENTER,
        content=process_ring,
        padding=20,
        border_radius=10,
        visible=False,
        scale=0
    )
    caixa_resposta_old = ft.Container(
        bgcolor=COR_CAIXA,
        animate=ft.Animation(duration=400, curve=ft.AnimationCurve.EASE_OUT),
        padding=10,
        border_radius=10,
        visible=False,
        scale=0,
        on_click=voltar_carousel,
        ink=True,
    )

    caixa_resposta_new = ft.Container(
        bgcolor=COR_CAIXA,
        animate=ft.Animation(duration=400, curve=ft.AnimationCurve.EASE_OUT),
        padding=10,
        border_radius=10,
        visible=False,
        scale=0,
        on_click=avancar_carousel,
        ink=True,
    )

    boxes = [caixa_resposta_old, caixa_resposta, caixa_resposta_new]
    offsets = [-1, 0, 1]

    def adicionar_caixa_salva(sessao):
        idx_desta_sessao = len(sessions) - 1  # posição dela em `sessions`

        def ao_clicar(e, idx=idx_desta_sessao):
            nonlocal current_session
            current_session = idx

            if sessao in sessions:
                current_session = sessions.index(sessao)
                update_carousel()

            update_carousel()

        def deleti(e):
            nonlocal current_session
            print('Deletiendo...')
            listView_salvos.controls.remove(caixa)

            if sessao in sessions:
                idx_apagado = sessions.index(sessao)

                if current_session == idx_apagado:
                    if len(sessions) == 1:
                        current_session = -1
                    elif idx_apagado == len(sessions) - 1:
                        current_session -= 1
                    else:
                        pass
                elif idx_apagado < current_session:
                    current_session -= 1

                sessions.remove(sessao)

            if not sessions:
                caixa_resposta.scale = 0
                btn_more.visible = False
                caixa_resposta.content = ft.Container()

            update_carousel()
            page.update()

        btn_close = ft.TextButton(
            content=ft.Text("X", weight=ft.FontWeight.BOLD),
            width=30,
            height=30,
            on_click=lambda e: deleti(e),
            style=ft.ButtonStyle(
                padding=0,
                shape=ft.CircleBorder(),

                color={
                    ft.ControlState.DEFAULT: '#bb2d30',
                    ft.ControlState.HOVERED: COR_FUNDO,
                },
                bgcolor={
                    ft.ControlState.DEFAULT: '#384832',
                    ft.ControlState.HOVERED: '#bb2d30',
                }
            )
        )

        caixa = ft.Container(
            content=ft.Row(controls=[ft.Text(sessao["input"], color=COR_FUNDO, weight=ft.FontWeight.BOLD), btn_close]),
            bgcolor=COR_TEXTO_ESCURO,
            animate=ft.Animation(duration=600, curve=ft.AnimationCurve.EASE_OUT),
            scale=0,
            padding=5,
            border_radius=15,
            on_click=ao_clicar,
            ink=True,
        )
        caixa.scale = 1
        listView_salvos.controls.append(caixa)

        page.update()

    listView_salvos = ft.Row(
        spacing=8,
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.START)

    lista_salvos = ft.Container(
        width=400,
        height=65,
        alignment=Alignment.CENTER,
        content=listView_salvos
    )

    main_container = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Container(
                expand=True,
                alignment=ft.Alignment.CENTER_RIGHT,
                content=caixa_resposta_old,
                padding=0,

            ),

            caixa_resposta,

            ft.Container(
                expand=True,
                alignment=ft.Alignment.CENTER_LEFT,
                content=caixa_resposta_new,
            )
        ]
    )
    update_carousel()
    page.add(
        ft.Container(
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[inpute, btn]
            )
        ),
        lista_salvos, main_container, btn_more
    )


app = flet_fastapi.app(main, assets_dir=caminho_assets)