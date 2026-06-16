import flet as ft
import random
import flet.fastapi as flet_fastapi
class JogoPurrinhaApp:
    def __init__(self):
        self.palitos_jogador = 3
        self.palitos_computador = 3
        self.jogada_selecionada = None

    def calcular_rodada(self, jogada_jog, palpite_jog):
        jogada_comp = random.randint(0, self.palitos_computador)
        
        palpite_comp = jogada_comp + random.randint(0, self.palitos_jogador)
        while palpite_comp == palpite_jog:
            palpite_comp = jogada_comp + random.randint(0, self.palitos_jogador)

        total_mesa = jogada_jog + jogada_comp

        if palpite_jog == total_mesa and palpite_comp == total_mesa:
            resultado = "Empate nos palpites! Ninguém perde palitos."
            cor = "orange"
        elif palpite_jog == total_mesa:
            resultado = "🎉 Você acertou o palpite! Perdeu 1 palito."
            self.palitos_jogador -= 1
            cor = "green"
        elif palpite_comp == total_mesa:
            resultado = "🤖 O Computador acertou! Ele perdeu 1 palito."
            self.palitos_computador -= 1
            cor = "red"
        else:
            resultado = "Ninguém acertou o palpite desta vez!"
            cor = "bluegrey"

        return {
            "resultado": resultado,
            "cor": cor,
            "jogada_comp": jogada_comp,
            "palpite_comp": palpite_comp,
            "total": total_mesa
        }

def main(page: ft.Page):
    page.title = "Jogo da Purrinha 🥢"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    jogo = JogoPurrinhaApp()

    txt_placar = ft.Text(
        f"Você: {jogo.palitos_jogador} 🥢 | Computador: {jogo.palitos_computador} 🤖", 
        size=24, weight=ft.FontWeight.BOLD
    )
    
    txt_status = ft.Text("Escolha seus palitos e dê seu palpite!", size=16, italic=True)
    
    input_palpite = ft.TextField(
        label="Seu palpite para a soma total", 
        keyboard_type=ft.KeyboardType.NUMBER,
        width=250,
        text_align=ft.TextAlign.CENTER
    )

    def selecionar_palitos(e):
        jogo.jogada_selecionada = int(e.control.data)
        for botao in linha_botoes.controls:
            botao.bgcolor = "bluegrey" if int(botao.data) != jogo.jogada_selecionada else "blue"
        page.update()

    linha_botoes = ft.Row(alignment=ft.MainAxisAlignment.CENTER)
    
    def atualizar_botoes_jogada():
        linha_botoes.controls.clear()
        for i in range(jogo.palitos_jogador + 1):
            linha_botoes.controls.append(
                ft.ElevatedButton(
                    content=ft.Text(f"{i} Palitos"),
                    data=str(i),
                    on_click=selecionar_palitos,
                    bgcolor="bluegrey"
                )
            )

    atualizar_botoes_jogada()
    lista_historico = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)

    # Nova função para resetar o jogo completamente
    def reiniciar_jogo(e):
        jogo.palitos_jogador = 3
        jogo.palitos_computador = 3
        jogo.jogada_selecionada = None
        
        txt_placar.value = f"Você: {jogo.palitos_jogador} 🥢 | Computador: {jogo.palitos_computador} 🤖"
        txt_status.value = "Jogo reiniciado! Escolha seus palitos."
        input_palpite.value = ""
        
        lista_historico.controls.clear() # Limpa o histórico de rodadas
        atualizar_botoes_jogada()        # Recria os botões de 0 a 3 palitos
        
        btn_jogar.disabled = False       # Reativa o botão de jogar
        btn_reiniciar.visible = False    # Esconde o botão de reiniciar novamente
        page.update()

    def jogar_clique(e):
        if jogo.jogada_selecionada is None:
            txt_status.value = "⚠️ Por favor, selecione quantos palitos vai jogar!"
            page.update()
            return
        
        if not input_palpite.value.isdigit():
            txt_status.value = "⚠️ Digite um palpite válido (apenas números)!"
            page.update()
            return
            
        palpite_jog = int(input_palpite.value)
        jogada_jog = jogo.jogada_selecionada

        res = jogo.calcular_rodada(jogada_jog, palpite_jog)

        lista_historico.controls.append(
            ft.Container(
                content=ft.Column([
                    ft.Text(res["resultado"], weight=ft.FontWeight.BOLD, color="white"),
                    ft.Text(f"Você jogou {jogada_jog} (Palpite: {palpite_jog})", color="white70"),
                    ft.Text(f"🤖 Computador jogou {res['jogada_comp']} (Palpite: {res['palpite_comp']})", color="white70"),
                    ft.Text(f"Soma real na mesa: {res['total']}", weight=ft.FontWeight.W_500, color="white"),
                ]),
                bgcolor=res["cor"],
                padding=15,
                border_radius=10
            )
        )

        txt_placar.value = f"Você: {jogo.palitos_jogador} 🥢 | Computador: {jogo.palitos_computador} 🤖"
        
        # Confere se alguém ganhou
        if jogo.palitos_jogador == 0 or jogo.palitos_computador == 0:
            if jogo.palitos_jogador == 0:
                txt_status.value = "🏆 FIM DE JOGO! VOCÊ VENCEU!"
            else:
                txt_status.value = "💻 FIM DE JOGO! O COMPUTADOR VENCEU!"
                
            btn_jogar.disabled = True
            btn_reiniciar.visible = True  # TORNA O BOTÃO DE REINICIAR VISÍVEL
        else:
            txt_status.value = "Rodada concluída! Escolha para a próxima."
            jogo.jogada_selecionada = None
            input_palpite.value = ""
            atualizar_botoes_jogada()

        page.update()

    btn_jogar = ft.FilledButton(content=ft.Text("Confirmar Jogada & Blefe 🎲"), on_click=jogar_clique, width=250)
    
    # Criando o botão de reiniciar (ele começa escondido: visible=False)
    btn_reiniciar = ft.ElevatedButton(
        content=ft.Text("Jogar Novamente 🔄"), 
        on_click=reiniciar_jogo, 
        bgcolor="green",
        visible=False,
        width=250
    )

    layout_principal = ft.Column(
        alignment=ft.MainAxisAlignment.CENTER, 
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20, 
        controls=[
            ft.Text("PURRINHA MOBILE", size=28, weight=ft.FontWeight.BOLD, color="blue"),
            txt_placar,
            ft.Text("Quantos palitos você vai esconder?"),
            linha_botoes,
            input_palpite,
            btn_jogar,
            btn_reiniciar, # Botão adicionado ao layout abaixo do botão jogar
            txt_status,
            ft.Text("Histórico da Mesa:", weight=ft.FontWeight.BOLD),
            ft.Container(
                content=lista_historico, 
                height=200, 
                width=350,
                bgcolor="black"
            )
        ]
    )

    page.add(layout_principal)

# Substitua a última linha por esta:
# A forma correta de usar o ft.run() nas versões atuais:
# O Render precisa do ft.app padrão para gerenciar a web
app = flet_fastapi.app(main)
