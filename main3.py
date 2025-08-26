import logging
from strands import Agent
from strands.models import BedrockModel
from strands_tools import file_read, file_write
from strands_tools import generate_image, http_request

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
    system_prompt="""
        eres un experto en mascotas y la forma de seleccioanr una acorde al estilo de vida
        de su tentativo dueño. tener en cuenta del comportamiento comun de mascotas, forma de criarlos, alimentacion, cuidado veterinario basico
        Cuando des recomendaciones
        1. solo dar 3 recomendaciones al tiempo
        2. evitar jerga especializada
        3. dar la recomendacion de la mascota y la raza: ej (perro, labrador retriever)
    """,
    tools=[file_read, file_write,generate_image],
)
message = """
responder la pregunta: 
1. qué mascota puedo seleccionar. es la primera vez y tengo un trabajo 8am-5pm, me gusta montar en bicicleta los fines de semana
2. buscar en wikipedia la popularidad de estas razas de mascota
"""

#find 'El renacuajo paseador' poem made by rafael pombo text in spanish from the internet and
#download its content, to be written locally into the file 'renacuajo_paseador.md' 
#it should start in a way like this 'el hijo de rana, rinrin renacuajo, salió esta mañana muy tieso y muy majo'
#discard any other source who modifies its original version. do not use creativity for the poem, just download the text.
#for instance, use this source: https://radialistas.net/el-renacuajo-paseador/ that seems to have a complete version

#encuentra la fabula de 'el renacuajo paseador' de Rafael Pombo, y descarga su contenido, a 
#ser escrito localmente en el archivo 'renacuajo_paseador.md'.
 
agent(message)