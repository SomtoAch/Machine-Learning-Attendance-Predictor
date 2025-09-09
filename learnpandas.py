import pandas
import numpy
import datetime
import matplotlib
from matplotlib import pyplot
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

data = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
data_2 = [y for y in range(10)]

index = [x for x in range(len(data))]

my_series = pandas.Series(data, index)

# when using data we get a dtype of object, when using data_2 we get a dtype of int64

#print(my_series)

#print(my_series[5])

#f is the letter at index 5, and the 6th letter in the alphabet
#the standard numerical index is always valid for calling, regardless of the index used in the initialisation

nums = [n+1 for n in range(6)]

array = numpy.array([[a*1 for a in nums], [a*2 for a in nums], [a*3 for a in nums], [a*4 for a in nums], [a*5 for a in nums], [a*6 for a in nums]])

my_dataframe = pandas.DataFrame(array, nums, nums)

#print(my_dataframe)

def toDT(inp):

    if type(inp) == float:
        return inp

    inp=str(inp)
    year = inp[6:]
    month = inp[3:5]
    day = inp[0:2]

    date = year+'-'+month+'-'+day

    return date

tickets_stock_dataframe = pandas.read_csv('ticket-stock.csv')
tickets_transactions_dataframe = pandas.read_csv('ticket-transactions.csv')
tickets=[]

today = str(datetime.datetime.today()).split()[0]

for i in range(len(tickets_transactions_dataframe)):
    if tickets_transactions_dataframe['Transaction Type'][i] == 'Tickets' and (toDT(str(tickets_transactions_dataframe['Payout Date'][i])) > today or not(tickets_transactions_dataframe['Payout Date'][i])):
        tickets.append(tickets_transactions_dataframe['Event Ticket'][i])

for e in range(len(tickets)):
    
    i = list(tickets_transactions_dataframe['Event Ticket']).index(tickets[e])

    if e == 0:
        next_payout = tickets[e]
        npi = list(tickets_transactions_dataframe['Event Ticket']).index(tickets[e])
    else:
        if toDT(tickets_transactions_dataframe['Payout Date'][i]) < toDT(tickets_transactions_dataframe['Payout Date'][npi]):
            next_payout = tickets[e]
            npi = list(tickets_transactions_dataframe['Event Ticket']).index(tickets[e])

#print(tickets)
#print(next_payout)

#print('ticket_stock_dataframe.loc() returns a value of type '+str(type(tickets_stock_dataframe.loc())))

#print(tickets_stock_dataframe.loc[0])

#print()

#dataframe.head(n=5) prints the first n rows of dataframe
#print(tickets_stock_dataframe.head())

#print(tickets_stock_dataframe.tail())

#print(tickets_stock_dataframe.info())

#print(tickets_stock_dataframe.shape)

#print(tickets_stock_dataframe.dtypes)

#print(tickets_stock_dataframe['Cost'].describe())

#print()

#print(tickets_transactions_dataframe['Transaction Type'].value_counts(dropna=False, normalize=True))

#print(tickets_transactions_dataframe['Transaction Type'].value_counts()['Tool'])

tickets_stock_dataframe['False'] = [numpy.nan]*len(tickets_stock_dataframe)

#print(tickets_stock_dataframe)

#row headings are on axis 0, column headings are on axis 1. inplace deletes data permanently
tickets_stock_dataframe.drop('False', axis=1, inplace=True)
#print(tickets_stock_dataframe)

tickets_stock_dataframe.drop(11)

#print(tickets_stock_dataframe.loc[[0,2,4], ['Ticket', 'Cost']])

#print(tickets_stock_dataframe == 54.00)

#.loc[] uses row names to locate rows
#.iloc[] uses row indices to locate row

#square brackets with columns selectors outside the conditional statement return only the columns selected. the conditional is run on every column
#print(tickets_stock_dataframe[tickets_stock_dataframe == 54][['Cost', 'Est. Value']])

#putting the column selector inside the conditional runs the conditional statement on only the selected column, but still displays data from every column for the rows that qualify
# this statement returns the data for all rows that have an est. value greater than 100
#print(tickets_stock_dataframe[tickets_stock_dataframe['Est. Value'] > 100])

# returns rows for which the est. value is 1.5x the cost or greater. ie tickets that are estimated to give me a 1.5x return or better
#print(tickets_stock_dataframe[tickets_stock_dataframe['Est. Value'] / tickets_stock_dataframe['Cost'] >= 1.5])

tickets_stock_dataframe.set_index('Ticket', inplace=True)
#print(tickets_stock_dataframe)

#tickets_stock_dataframe.reset_index(inplace=True) resets the index
#print(tickets_transactions_dataframe)

#only drops rows with less than 6 non-null values
tickets_transactions_dataframe.dropna(thresh=6, inplace=True)

#print(tickets_transactions_dataframe[(tickets_transactions_dataframe['Transaction Type'] == 'Membership')]['Membership'])

#tickets_transactions_dataframe.fillna(value=False, inplace=True)
#print(tickets_transactions_dataframe)

#print(tickets_transactions_dataframe.groupby('Transaction Type').describe())

membership_dataframe = tickets_transactions_dataframe[tickets_transactions_dataframe['Transaction Type'] == 'Membership']

#print(membership_dataframe['Membership'].value_counts())

# .apply(func) takes every item in a colum  and uses it as input for the named function, then replaces it with the value returned by the function. if no return, None is returned.
# does not change the dataframe by itself
tickets_transactions_dataframe['Transaction Date'] = tickets_transactions_dataframe['Transaction Date'].apply(toDT)
tickets_transactions_dataframe['Event Date'] = tickets_transactions_dataframe['Event Date'].apply(toDT)
tickets_transactions_dataframe['Payout Date'] = tickets_transactions_dataframe['Payout Date'].apply(toDT)

#print(tickets_transactions_dataframe)

# takes a string that includes the name of a club, and returns the club
def findClub(name):
    name = str(name)
    name_list = name.split()
    for word in name_list:
        if word == 'Chelsea':
            return 'Chelsea'
        elif word == 'Spurs':
            return 'Spurs'
        elif word == 'U' or word == 'United':
            return 'United'
        elif word == 'City' or word == 'C':
            return 'City'
        
tickets_stock_dataframe.reset_index(inplace=True)

#creates club column and fills it with 'N/A'
club_column = ['N/A'] * len(tickets_stock_dataframe)
tickets_stock_dataframe.insert(1, 'Club', club_column)

# Takes the ticket column and passes each item into the findClub() function. turns the outputted series into a list and saves it in a variable
club_series = list(tickets_stock_dataframe['Ticket'].apply(findClub))

# takes the club column value for the ith row and replaces it with the ith element in the club_series list
for i in range(len(tickets_stock_dataframe)):
    tickets_stock_dataframe.loc[i, 'Club'] = club_series[i]

tickets_stock_dataframe['Event Date'] = tickets_stock_dataframe['Event Date'].apply(toDT)
tickets_stock_dataframe.sort_values('Event Date', inplace=True)

#print(tickets_stock_dataframe)

### MATPLOTLIB ###

#numpy.random.randn(y, x) generates a numpy ndarray of size x, y and fills it with random numbers with mean 0 and variance 1
my_dataframe = pandas.DataFrame(numpy.random.randn(100,4), columns=["Mon", "Tue", "Wed", "Thu"])
#print(my_dataframe)


#my_dataframe.hist(bins=100, grid=False)

#my_dataframe["Mon"].abs().plot(kind='line', grid=True, figsize=(10,5))
#my_dataframe.plot(kind='scatter', x="Mon", y="Tue")

#use show to display plotted graphs
#matplotlib.pyplot.show()

### linear regression models ###

# dataframe containing linked data on diabetes patients
diabetes_dataframe = pandas.DataFrame(load_diabetes().data, columns=load_diabetes().feature_names)

X = diabetes_dataframe

# i believe this is the blood sugar target for patients. the linear regression model is trying to find a relation between this target and the 10 variables we have for each patient. Of course we already know the correct targets for each patient. We will use these targets to create our model(regression line and error) and then check its accuracy
y = load_diabetes().target

# this function partitions the data into a set that will be used to train/ develop our model and a set that will be used to test our model. We want an 80/20 split, so we set the test size to 0.2. random_state is like a variable
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state=42)

lr = LinearRegression()

lr.fit(X_train, y_train)

y_pred = lr.predict(X_test)

# y-intercept
intercept = lr.intercept_

# average squared distance between actual and predicted y values
mse = mean_squared_error(y_test, y_pred)

# average absolute distance between actual and predicted y values
mae= mean_absolute_error(y_test, y_pred)

# how well the model fits the data - the square of the correlation coefficient
r2 = r2_score(y_test, y_pred)
pyplot.scatter(y_test, y_pred)
pyplot.plot([y.min(), y.max()], [y.min(), y.max()], color='red')
pyplot.xlabel = "Actual data"
pyplot.ylabel = "Predicted data"
pyplot.show()