####  PROJECT FISH ###
    A pond monitoring and early warning system



### project archtecture ####
frontend ------------>>>  streamlit or react
backend  ------------>>>  Python (FastAPI) + SQLite
sensors ------------->>>  simulator now, real sensors later
models   ------------>>>  4 classifiers & 1 regressors 
### FULL BLUEPRINT AND OPERATION ###

phase 1-data
## sensory data simulator ##
      #Sensory data required;
         1 Water oxygen levels
         2 Water temperatures
         3 Water PHl levels
         4 Water level  
 
## Training data ##
        1  All sensory data
        
##Sorce of data ##
       1.A sensory simulator script via API
       2.real sensors after project successeds. 

##procedure ##
A simulator script generats all the required data and and sends it to the main database via an API , the format of the table in which the data is saved is to include the required features the model should use to make a prediction. I.e every time a prediction is run, 5 recent raws in the data base are selected and required features are extracted for prediction, (depending on the time frame being predicted).


phase 2-
 ### Mode of prediction ###
   A  nueral network model is to be used forecasting predictions for diffferent time frames, e.g 1-6 next hours , this means it is a multi-variable and multi-output timeseries modal



phase 3-  
 


