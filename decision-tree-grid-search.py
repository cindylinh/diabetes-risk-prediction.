Python 3.11.9 (v3.11.9:de54cf5be3, Apr  2 2024, 07:12:50) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
Type "help", "copyright", "credits" or "license()" for more information.
>>> import Orange
... from sklearn.datasets import load_iris
... from sklearn.model_selection import GridSearchCV
... from sklearn.tree import DecisionTreeClassifier
... from sklearn.pipeline import Pipeline
... from sklearn import preprocessing
... from sklearn.model_selection import StratifiedKFold
... 
... #Create a scikit-learn pipeline with the desired preprocessor and estimator
... pipeline = Pipeline([
...     ('classifier', DecisionTreeClassifier(max_features='sqrt', random_state=42))  # Your classifier (e.g., Decision Tree) 
... ])
... 
... #define the hyperparameter search grid
... param_grid = {
...     'classifier__max_depth': [2, 4, 8, 16, 24, 32]
... }
... 
... #create the GridSearchCV object and fit it into data
... grid_search = GridSearchCV(pipeline, param_grid, n_jobs=1, scoring='accuracy', 
...                            cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42))
... grid_search.fit(in_data.X, in_data.Y)
... 
... #print the best hyperparameters and corresponding scores
... print("Best hyperparameters:", grid_search.best_params_)
... print("Best score:", grid_search.best_score_)
