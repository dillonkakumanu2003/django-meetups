from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def index(request):
    meetups = [
        {"title": "Book Meetup", "location": "New York", "slug": "book-meetup"},
        {"title": "Movie Meetup", "location": "Paris", "slug": "movie-meetup"},
        {"title": "Anime Meetup", "location": "Chicago", "slug": "anime-meetup"},
        {"title": "Relaxing Meetup", "location": "Thailand", "slug": "relax-meetup"},
        {"title": "Social Meetup", "location": "Brazil", "slug": "social-meetup"},
        {"title": "Dating Meetup", "location": "Australia", "slug": "dating-meetup"},
    ]
    return render(
        request,
        "meetups/home.html",
        {
            "show": True,
            "meetups_list": meetups,
        },
    )
