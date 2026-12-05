def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    liked=0
    for i in range (len(taste)):
        liked+=(taste[i]*movie[i])
    return liked
