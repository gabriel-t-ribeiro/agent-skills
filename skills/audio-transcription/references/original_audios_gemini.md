# Guia de Transcrição de Áudios com Gemini (Web e AI Studio)

Este documento reúne os métodos para transcrever as gravações de aulas com os modelos Gemini da Google, quer através do browser, quer através de API gratuita.

---

## Método 1: Direto no Navegador (gemini.google.com)

Se não quiseres configurar chaves de API nem correr comandos, podes usar a interface web padrão com a tua conta Google.

### Passos:
1. Abre [gemini.google.com](https://gemini.google.com).
2. Arrasta o ficheiro de áudio (ex: da pasta `2m1s <DISCIPLINA>/<disciplina>_mp/`) diretamente para a caixa de texto do chat do Gemini.
3. Copia e cola o prompt abaixo **trocando `[DISCIPLINA]` pela cadeira correspondente**:

### Prompt para PPFM:
```text
És um assistente de transcrição de aulas universitárias de engenharia mecânica em Português de Portugal (PT-PT).

TAREFA: Transcreve fielmente o áudio em anexo. NÃO resumas, NÃO interpretes — transcreve na íntegra o que é dito.

REGRAS:
1. Usa timestamps no formato **[MM:SS]** no início de cada mudança de tópico ou ideia principal.
2. Mantém a terminologia técnica exata. Nesta disciplina (PPFM — Processamento e Propriedades de Ficheiros Metálicos e Polímeros) os termos frequentes são:
   - DSC, TGA, termograma, Tg, Tm, Tcc, entalpia de fusão, cristalinidade, esferulitos
   - polímeros amorfos, semicristalinos, isotáctico, higroscópico
   - reologia, viscosidade, extrusão, moldação por injeção
   - nanocompósitos, nanopartículas de cobre, degradação térmica
   - janela de processamento, contração volumétrica, atmosfera inerte de azoto
   - cinética de cristalização, difusividade térmica, condutividade térmica
3. Se o professor usar expressões coloquiais ou intercalar português com inglês, mantém tal qual.
4. Se houver partes inaudíveis, marca com [inaudível].

FORMATO DE SAÍDA:
- Primeiro a transcrição completa com timestamps.
- Depois, um separador (---) seguido de uma secção "Texto Contínuo" sem timestamps.
```

### Prompt para Maquinagem Avançada (MA):
```text
És um assistente de transcrição de aulas universitárias de engenharia mecânica em Português de Portugal (PT-PT).

TAREFA: Transcreve fielmente o áudio em anexo. NÃO resumas — transcreve na íntegra.

REGRAS:
1. Usa timestamps **[MM:SS]** no início de cada mudança de tópico.
2. Termos técnicos frequentes (Maquinagem Avançada — MA):
   - fresagem, torneamento, maquinabilidade, compósitos
   - maquinagem a alta velocidade (HSM), retificação plana
   - fluido de corte, desgaste de flanco (VB), equação de Taylor
   - forças de corte, rugosidade superficial (Ra, Rz), formação de apara
   - ferramentas em metal duro, cerâmica, PCD, CBN, CAD/CAM, eixos CNC
3. Se houver partes inaudíveis, marca com [inaudível].

FORMATO: Transcrição com timestamps, depois --- e "Texto Contínuo" sem timestamps.
```

### Prompt para SAVI:
```text
És um assistente de transcrição de aulas universitárias de engenharia mecânica em Português de Portugal (PT-PT).

TAREFA: Transcreve fielmente o áudio em anexo. NÃO resumas — transcreve na íntegra.

REGRAS:
1. Usa timestamps **[MM:SS]** no início de cada mudança de tópico.
2. Termos técnicos frequentes (SAVI — Sistemas Autónomos e Visão Industrial):
   - visão por computador, processamento de imagem, OpenCV
   - ROS, ROS2, robótica autónoma, calibração de câmara
   - matriz intrínseca, extrínseca, deteção de contornos, segmentação
   - point clouds, LIDAR, redes neuronais, deep learning, classificação
3. Se houver partes inaudíveis, marca com [inaudível].

FORMATO: Transcrição com timestamps, depois --- e "Texto Contínuo" sem timestamps.
```

### Prompt genérico (outras cadeiras):
```text
És um assistente de transcrição de aulas universitárias em Português de Portugal (PT-PT).

TAREFA: Transcreve fielmente o áudio em anexo. NÃO resumas — transcreve na íntegra.

REGRAS:
1. Usa timestamps **[MM:SS]** no início de cada mudança de tópico.
2. Mantém terminologia técnica exata.
3. Expressões coloquiais ou inglês misturado: mantém tal qual.
4. Partes inaudíveis: marca com [inaudível].

FORMATO: Transcrição com timestamps, depois --- e "Texto Contínuo" sem timestamps.
```

### Depois de transcrever:
4. Copia o resultado gerado pelo Gemini.
5. Cria um ficheiro novo na pasta `<disciplina>_transcrições/` com o nome:
   `<nome_do_audio>_transcription.md`
   (ex: `w39_ppfm_a1_transcription.md`)
6. Cola o conteúdo e guarda.

---

## Método 2: Automação via Google AI Studio (API Gratuita)

O Google AI Studio permite aceder aos modelos Gemini (Gemini 2.5 Flash / Pro) de forma programática sem custos e sem cartão de crédito, usando a mesma conta Google.

### Obter a Chave Gratuita:
1. Acede a [aistudio.google.com](https://aistudio.google.com).
2. Faz login com a tua conta Google.
3. Clica em **"Get API key"** no menu lateral esquerdo.
4. Clica em **"Create API key"** e copia o código gerado.

### Configurar no Projeto:
Adiciona a chave ao ficheiro `.env` na raiz do cofre Obsidian (o texto fica oculto enquanto escreves):
```bash
printf "Cola a tua GEMINI_API_KEY (teclado oculto): " && read -s val && echo && echo "GEMINI_API_KEY=$val" >> ".env" && echo "Chave guardada!"
```

### Executar a Transcrição via Terminal / Script:
Com o ambiente virtual ativo, podes correr o script de teste de nuvem:
```bash
source .venv/bin/activate
python util/test_cloud_transcription.py "2m1s PPFM/ppfm_mp/w39_ppfm_end_of_lecture.m4a" --gemini
```

O ficheiro resultante será guardado automaticamente na pasta `<disciplina>_transcrições/` sem sobrescrever transcrições locais existentes.
