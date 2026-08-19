from django.shortcuts import render


def home(request):
    projects = [
        {
            'title': 'Brawler Fighting Game',
            'description': 'A 2D Street Fighter-style fighting game built in Python using Pygame, showcasing Object-Oriented Programming (OOP) concepts.',
            'stack': ['Python', 'Pygame', 'Digital Art'],
        },
        {
            'title': 'Isekai Survivor',
            'description': "A roguelike shoot 'em up video game where players control an automatically attacking character while battling continuous waves of monsters, aiming to survive the onslaught for as long as possible.",
            'stack': ['Python', 'Pygame', 'Digital Art'],
        },
        {
            'title': 'Alien Blaster',
            'description': 'A spaceship game where you dodge and destroy meteors.',
            'stack': ['Python', 'Pygame', 'Digital Art'],
        },
    ]

    skills = [
        'Python', 'Art', 'Music', 'Problem Solving', 'Creative thinking', 'Technical learning'
    ]

    context = {
        'projects': projects,
        'skills': skills,
    }
    return render(request, 'home.html', context)