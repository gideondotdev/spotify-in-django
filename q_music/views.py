from django.shortcuts import render
# Create your views here.

#top artists api 
def top_artists(request):


    import http.client

    conn = http.client.HTTPSConnection("spotify-scraper.p.rapidapi.com")

    headers = {
    'x-rapidapi-key': "c637ef1e3cmsha63ab5c1733b1e1p170f7ejsnc7b3f50d4ebb",
    'x-rapidapi-host': "spotify-scraper.p.rapidapi.com",
    'Content-Type': "application/json"
    }

    conn.request("GET", "/v1/chart/artists/top?type=weekly", headers=headers)
    res = conn.getresponse()
    data = res.read()#this is what i need to iterate through all the top_artists credentials
    print(data.decode("utf-8"))

    artists_info = []

#if 'artists' in data:
#        for artist in data['artists']:
#            name = artist.get('name','No Name')
#            avatar_url = artist.get('visuals',{}).get('avatar',[{}])[0].get('url','No URL')
#            artist_id = artist.get('id','No ID')
#            artists_info.append((name,avatar_url,artist_id))

#        return artists_info

#    return render(request,'index.html')


def index(request):
    return render(request,'index.html')