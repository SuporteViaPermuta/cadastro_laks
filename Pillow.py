from PIL import Image
import os

def processar_imagem(caminho_entrada, caminho_saida):
    # Abre a imagem
    with Image.open(caminho_entrada) as img:
        # Converte para RGBA (transparência compatível com PNG)
        img = img.convert("RGBA")
        
        # Redimensiona para 256x256
        img = img.resize((256, 256), Image.LANCZOS)

        # Garante que o caminho de saída existe
        os.makedirs(os.path.dirname(caminho_saida), exist_ok=True)
        
        # Salva como PNG
        img.save(caminho_saida, format="PNG")
        print(f"Imagem salva em: {caminho_saida}")

# Exemplo de uso
# processar_imagem(r"C:\Users\Gabriel Oliveira\Desktop\Laks App Cadastro Associado\tmp_logo.png", r"C:\Users\Gabriel Oliveira\Desktop\Laks App Cadastro Associado\tmp_logos.png")
