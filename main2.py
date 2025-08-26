import logging
from strands import Agent
from strands.models import BedrockModel
from strands_tools import file_read, file_write, generate_image

# Enables Strands debug log level
logging.getLogger("strands").setLevel(logging.DEBUG)

# Sets the logging format and streams logs to stderr
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler()]
)

# Create a Bedrock model instance
bedrock_model = BedrockModel(
    model_id="anthropic.claude-3-sonnet-20240229-v1:0", #"us.amazon.nova-premier-v1:0",
    temperature=0.3,
    top_p=0.8,
)

agent = Agent(
    model=bedrock_model,
    tools=[file_read, file_write,generate_image],
)
message = """
Actúa como un asistente de investigación literaria con acceso a internet.
1. Busca la VERSIÓN COMPLETA del cuento clásico 'La Liebre y la Tortuga' de dominio público en español para niños de 3 a 5 años.
2. Asegúrate de usar una fuente fiable y libre de derechos de autor.
3. Extrae el TEXTO COMPLETO y límpialo eliminando anuncios, enlaces innecesarios o elementos ajenos a la historia.
4. Presenta el resultado en formato 'Markdown' y escribelo localmente en archivo con nombre 'liebre_tortuga.md', usando:
    - Título principal
    - Subtítulos para cada sección relevante de la historia.
    - Negritas para nombres de personajes.
    - Citas para diálogos.
5. No incluyas comentarios adicionales, solo el texto formateado.
6. genera una imagen relacionada con el contenido del cuento. llámala 'liebre_tortuga.png'
"""

#find 'El renacuajo paseador' poem made by rafael pombo text in spanish from the internet and
#download its content, to be written locally into the file 'renacuajo_paseador.md' 
#it should start in a way like this 'el hijo de rana, rinrin renacuajo, salió esta mañana muy tieso y muy majo'
#discard any other source who modifies its original version. do not use creativity for the poem, just download the text.
#for instance, use this source: https://radialistas.net/el-renacuajo-paseador/ that seems to have a complete version

#encuentra la fabula de 'el renacuajo paseador' de Rafael Pombo, y descarga su contenido, a 
#ser escrito localmente en el archivo 'renacuajo_paseador.md'.
 
agent(message)