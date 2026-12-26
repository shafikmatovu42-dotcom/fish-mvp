####  PROJECT FISH ###
    A pond monitoring and early warning system



### project archtecture ####
frontend ------------>>>  streamlit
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
A simulator script generats all the required data and and sends it to the main database via an API , the format of the table in which the data is saved is to include the required features the model should use to make a prediction. I.e every time a prediction is ran recent raws in the data base are selected and required features are extracted for prediction, (depending on the time frame being predicted).


phase 2-
    ###. Mode of prediction###
   A randomforest regressor model and a ridge  model are to be used forecasting (the 4 conditions = 4 models(for now, but to be advance to 4conditions× 3timeframes =12models )) plus alert rules



phase 3- (off for now) 
## specie pridiction ##
 trained on photoes...a layer of an already trained model is to be based on.

phase 4-
 ## 


