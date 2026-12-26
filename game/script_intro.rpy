label intro: #The prologue of the game.

    #show neil_test base
    show max_b office
    show max_h hair1
    show max_f happy1
    show neil_test base at right

    $ renpy.pause(1.0)
    scene black
    #play music somberbattle1 fadein 1.0
    "Year 1459, Caris Calendar."
    "The Tower of the Celestial Tree."
    "On top of a sacred tower, an angel faces his superior. The flowers below are stained in crimson, corrupted by artificial starfire, losing their once white pure glow." 
    "For the Archangel, this is a new beginning. Angelkind will soon enter a glorious new dawn, where they will no longer be shackled by the past, and rise past the oppression of the god Acarion."
    "For the angel, this is an ending. To the end of a false dream, prophesied by a man who grew corrupt with power, and lost his soul along the way. Ending him here would be a mercy."
    "Beside the angel are allies from his long journey, unified by a single purpose."
    "The priest who found his true faith. The adventurer who found the end of that yellow brick road. And the demon who learned to love."
    #play sound rainfall fadein 1.0
    "The rain falls unceasingly, the pattering of drops in sync with the beat of their racing hearts. With bonds forged in fire, unable to be dampened by the seemingly hopeless situation in front of them, they stand together as one."
    "The Archangel looks at the young men with a bored gaze. For him, this was nothing. Just another group of insurgents trying to rebel against the status quo. Useless. They could not even compare to the power he wielded."
    "He looks to the angel holding his sword in defiance. Once upon a time, they were comrades. But now, he is nothing but an enemy - and enemies must be eliminated. Swiftly, efficiently, and mercilessly."
    "The angel looks back to the Archangel, holding his breath. He..."
    menu:
        "...tried to reason with the Archangel, one last time.":
            jump reason
        "...attacked immediately.":
            jump attack

label reason: 
    n "{i}I don't want to fight you.{/i}"
    n "It's not too late, Samael. We can work something out."
    n "You don't have to do this. So please, just put down your sword and listen to me."
    s "Is that so? You speak with such audacious words, ever the whining dog. Perhaps you need a reminder of the position you are in."
    n "It doesn't have to come to this! You are still... that same person I knew. Somewhere in there is that kind man who took care of me when I needed him most-"
    s "Enough. I will not be swayed by your words. You have made your choice, and now you must face the consequences."
    n "I... I understand. But please, just know that I never wanted it to come to this. I only wanted to protect those I care about. And wasn't that what you wanted too?"
    s "You speak of care and protection, yet you defy the very order that sustains our world. You have chosen your path, and I will not allow your misguided notions to jeopardize the balance we have fought to maintain."
    "There was no room for hollow words on the battlefield. Actions spoke louder than words. With a single strike, he would end it all."

    # Close up shot of falling n
    n "{i}Life was so simple.{w=1} Just follow orders and everything will be just alright.{/i}"
    n "{i}Fulfill your role in society and everyone will be happy.{/i}"
    n "{i}That's{w=0.1}.{w=0.1}.{w=0.1}. {w=1}what the Archangel says.{w=1} So{w=0.1}.{w=0.1}.{w=0.1}.{/i}"
    # Zooms out to full view
    n "{i}How did things turn out like this{w=0.1}.{w=0.1}.{w=0.1}.{w=0.1}?{/i}"

    $ renpy.pause(2.0)

    # This ends the game.

    return