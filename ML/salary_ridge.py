import pandas as pd
import numpy as np

def split_data(x,y):
    from sklearn.model_selection import train_test_split
    X_train , X_test , y_train ,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
    return X_train , X_test , y_train ,y_test



def scaler_function(X_train , X_test):
    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train_scaled,X_test_scaled


def cross_vld(alpha,X_train_scaled,y_train):
    from sklearn.linear_model import RidgeCV
    ridge_cv = RidgeCV(alphas=alpha, cv=5, scoring='neg_mean_squared_error')
    ridge_cv.fit(X_train_scaled,y_train)
    best_alpha = ridge_cv.alpha_
    return best_alpha

def model_train(best_alpha,X_train_scaled,y_train):
    from sklearn.linear_model import Ridge
    final_ridge = Ridge(alpha=best_alpha)
    final_ridge.fit(X_train_scaled,y_train)
    return final_ridge

def prediction(final_ridge,X_test_scaled):
    y_pred = final_ridge.predict(X_test_scaled)
    return y_pred

def comparison(y_pred, y_test):

    comparison_df = pd.DataFrame({
        'Actual': np.ravel(y_test[:5]),
        'Predicted': np.ravel(y_pred[:5])
    })

    print(comparison_df)





def evaluate_model(y_test, y_pred, X_test):
    import numpy as np
    from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
    
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    
    mae = mean_absolute_error(y_test, y_pred)
    
    r2 = r2_score(y_test, y_pred)
    
    n = X_test.shape[0]   
    p = X_test.shape[1]   
    
    adj_r2 = 1 - (1 - r2) * (n - 1) / (n - p - 1)

    print(f"RMSE:    {rmse:.4f}")
    print(f"MAE:     {mae:.4f}")
    print(f"R²:      {r2:.4f}")
    print(f"Adj R²:  {adj_r2:.4f}")

def linear_regression_model(X_train, y_train, X_test):
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_squared_error
    
    # Create model
    ols = LinearRegression()
    
    # Train model
    ols.fit(X_train, y_train)
    
    # Prediction
    y_pred = ols.predict(X_test)
    
    # RMSE
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    
    return ols, y_pred, rmse





import matplotlib.pyplot as plt
import numpy as np


import matplotlib.pyplot as plt
import numpy as np


def regression_plots(y_test, y_pred):

    y_test = np.ravel(y_test)
    y_pred = np.ravel(y_pred)

    residuals = y_test - y_pred

    plt.figure(figsize=(18, 5))


    # -------- 1. Actual vs Predicted Points --------
    plt.subplot(1, 3, 1)

    plt.scatter(
        range(len(y_test)),
        y_test,
        color='blue',
        label='Actual',
        alpha=0.7
    )

    plt.scatter(
        range(len(y_pred)),
        y_pred,
        color='red',
        label='Predicted',
        alpha=0.7
    )

    plt.xlabel("Data Points")
    plt.ylabel("Values")
    plt.title("Actual vs Predicted")
    plt.legend()


    # -------- 2. Scatter Plot --------
    plt.subplot(1, 3, 2)

    plt.scatter(
        y_test,
        y_pred,
        color='purple',
        alpha=0.7
    )

    plt.plot(
        [y_test.min(), y_test.max()],
        [y_test.min(), y_test.max()],
        'black',
        linestyle='--'
    )

    plt.xlabel("Actual Values")
    plt.ylabel("Predicted Values")
    plt.title("Scatter Plot")


    # -------- 3. Residual Plot --------
    plt.subplot(1, 3, 3)

    plt.scatter(
        y_pred,
        residuals,
        color='green',
        alpha=0.7
    )

    plt.axhline(
        y=0,
        color='black',
        linestyle='--'
    )

    plt.xlabel("Predicted Values")
    plt.ylabel("Residuals")
    plt.title("Residual Plot")


    plt.tight_layout()
    plt.show()




import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# df = pd.read_csv(r"C:\Users\zeesh\OneDrive\Desktop\Workspace\ML\Salary_dataset.csv")

# df = df.dropna()
# # Encode all categorical columns automatically
# for col in df.columns:
    
#     if df[col].dtype == "object":
        
#         encoder = LabelEncoder()
        
#         df[col] = encoder.fit_transform(df[col])

# # Correlation matrix of ALL features
# corr_matrix = df.corr()

# print(corr_matrix)

# # Encode categorical column
# encoder = LabelEncoder()

# df["Education Level"] = encoder.fit_transform(df["Education Level"])

# # Features
# x = df[["Years of Experience", "Education Level","Age"]]

# # Target
# y = df[["Salary"]]


df = pd.read_csv(r"C:\Users\zeesh\OneDrive\Desktop\Workspace\ML\Salary_dataset.csv")
df=df.dropna()
x = df[["Years of Experience","Age"]]
y= df[["Salary"]]

alphas = np.logspace(-4,4,50)
X_train , X_test , y_train ,y_test=split_data(x,y)
X_train_scaled, X_test_scaled = scaler_function(X_train,X_test)

best_alpha = cross_vld(alphas,X_train_scaled,y_train)
final_ridge = model_train(best_alpha,X_train_scaled,y_train)
y_pred = prediction(final_ridge,X_test_scaled)
evaluate_model(y_test, y_pred, X_test)
comparison(y_pred,y_test)
regression_plots(y_test, y_pred)