from keras.models import load_model  # Se necesita a tensor flow porque si no, keras no funciona.
from PIL import Image, ImageOps  # Esta linea de codigo procesa las imagenes en python
import numpy as np #esto importa la biblioteca numpy que es fundamental

def get_class(model_path, labels_path, image_path):

    # esta linea configura como numpy muestra los numeros
    np.set_printoptions(suppress=True)

    # esto carga el modelo
    model = load_model(model_path, compile=False)

    # y esto carga los labels
    class_names = open(labels_path, "r").readlines()

    #esta linea creo que crea un array vacio utilizando numpy
    #con una forma especifica para el model de deep learning
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

    # aca abre una imagen desde un archivo
    # y que image path debe ser reemplazado con la ruta de la imagen
    image = Image.open(image_path).convert("RGB")

    # redimensionar la imagen para que tenga al menos 224x224
    # y luego recortarla desde el centro
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    # convierte la imagen en una numpy array
    image_array = np.asarray(image)

    # esto normaliza la imagen
    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

    # carga la imagen 
    data[0] = normalized_image_array

    # Predice el modelo
    prediction = model.predict(data)
    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence_score = prediction[0][index]

    # esto imprime el resultado final de la prediccion del modelo
    return(class_name[2:], confidence_score)