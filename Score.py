import numpy as np
import streamlit as st
import pandas as pd

st.write(''' Predicción de la calificación  ''') #Titulo es predicción de peso
st.image("calificacion.jpeg", caption="Predicción del peso de una persona.") #inserta la imagen, el otro texto es el pie de figura

st.header('Datos personales') #Encabezado
#se crea una función
def user_input_features():
  # Entrada de datos
  Horas_estudio = st.number_input('Horas de Estudio:', min_value=0.0, max_value=100.0, value = 0, step = 1) #value es el valor que aparece por default
  Sueño = st.number_input('Horas de Sueño:',  min_value=0.0, max_value=24.0, value = 0, step = 1)
  Asistencia= st.number_input('Asistencia:', min_value=0.0, max_value=100.0, value = 0, step = 1)
  Calificacion_anterior = st.number_input('Calificacion anterior:', min_value=0.0, max_value=100.0, value = 0, step = 1)

#Agregamos nuestro conjunto de datos y sus nombres de columna deben ser iguales a las del archivo
  user_input_data = {'hours_studied':Horas_estudio,
                     'sleep_hours':Sueño,
                     'attendance_percent':Asistencia,
                     'previous_scores': Calificacion_anterior
                     }
#esta linea convierte el conjunto de datos en un dataframe
  features = pd.DataFrame(user_input_data, index=[0])

  return features

df = user_input_features()
datos =  pd.read_csv('Student_Score.csv', encoding='latin-1')
X = datos.drop(columns='exam_score')
y = datos['exam_score']

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=1615252)
LR = LinearRegression()
LR.fit(X_train,y_train)

b1 = LR.coef_
b0 = LR.intercept_
prediccion = b0 + b1[0]*df['hours_studied'] + b1[1]*df['sleep_hours'] + b1[2]*df['attendance_percent'] + b1[3]*df['previous_scores']

st.subheader('Cálculo de la calificación')
st.write('La calificación de la persona es:', prediccion)
