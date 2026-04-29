from django.shortcuts import render
from django.http import JsonResponse
from django.http import HttpResponse
# Create your views here.
import requests


def home(req):

    url= "https://api.jolpi.ca/ergast/f1/current/driverStandings"

    response = requests.get(url)
    data = response.json()

    standings = data['MRData']["StandingsTable"]["StandingsLists"][0]["DriverStandings"]

    drivers=[]

    for d in standings:
        drivers.append({
            'positionText':d['positionText'],
            'name':d["Driver"]["givenName"]+ " " + d["Driver"]["familyName"],
            'team':d["Constructors"][0]["name"],
            'points':d["points"]
        })

    top3 = standings[:3] 
    cons = standings[:3]
 

    season = data['MRData']["StandingsTable"]["season"]
    round = data['MRData']["StandingsTable"]["round"]


    return render(req, 'home.html',{
        'drivers':drivers, 
        'top3':top3,
        'season':season,
        'round': round,
        'cons':cons,
    })



def driver_standing(req):
    url = "https://api.jolpi.ca/ergast/f1/current/driverStandings"

    response = requests.get(url)
    data = response.json()

    return JsonResponse(data)




def drivers(req):
    return render(req,'driver.html')



def constructor(req):
    return render(req,'constructor.html')


def race(req):
    return render(req,'race.html')

def compare(req):
    return render(req,'compare.html')

# def drivers(req):
#     url = "https://api.jolpi.ca/ergast/f1/current/driverStandings"

#     response = requests.get(url)
#     data = response.json()
    
#     standings = data["MRData"]["StandingsTable"]["StandingsLists"][0]["DriverStandings"]

#     drivers=[]

#     for d in standings:
#         drivers.append({
#             'positionText':d['positionText'],
#             'name':d["Driver"]["givenName"]+ " " + d["Driver"]["familyName"],
#             'team':d["Constructors"][0]["name"],
#             'points':d["points"]
#         })

#     return render(req,'driver.html',{'drivers':drivers})















def live(req):
    pos_url = "https://api.openf1.org/v1/position?session_key=latest"
    lap_url = "https://api.openf1.org/v1/laps?session_key=latest"

    pos_data = requests.get(pos_url).json()
    lap_data = requests.get(lap_url).json()

    laps_dict = {}

    # store latest lap for each driver
    for lap in lap_data:
        driver = lap["driver_number"]
        laps_dict[driver] = lap["lap_number"]

    # attach lap to position data
    for driver in pos_data:
        number = driver["driver_number"]
        driver["lap"] = laps_dict.get(number, "-")

    context = {
        "positions": pos_data
    }

    return render(req,"live.html",context)


    # return JsonResponse(pos_url,lap_url,safe=False)











