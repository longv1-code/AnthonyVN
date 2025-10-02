# The script of the game goes in this file.

# defining characters
define a = Character("Anthony", color="#f4a461")
define i = Character("Ninomae Ina'nis", color="#9f77ae")
define w = Character("Waiter", color="#47525b")
define g = Character("Gator Guy", color="#a0d362")

# friends
define ABot = Character("ABot", color="#91b4a7")
define Joshua = Character("Joshua", color="#91b4a7")
define Sebastian = Character("Sebastian", color="#91b4a7")
define Shaun = Character("Shaun", color="#91b4a7")
define Christian = Character("Christian", color="#91b4a7")
define Sofia = Character("Sofia", color="#91b4a7")
define Jasmine = Character("Jasmine", color="#91b4a7")
define Stubs = Character("Stubs", color="#91b4a7")
define Tofu = Character("Tofu", color="#91b4a7")
define Charley = Character("Charley", color="#91b4a7")
define Kevin = Character("Kevin", color="#91b4a7")
define Elena = Character("Elena", color="#91b4a7")

# images
image bg cherryBlossom = "images/bg cherryBlossom.jpg"
image ina pose = "images/ina pose.png"
image ina stand art = "images/ina stand art.png"
image ina stand regular = "images/ina stand regular.png"
image waiter = "images/waiter.png"
image bg black = "images/bg black.jpg"
image bg movie lobby = "images/bg movieLobby.jpg"
image bg art = "images/bg art.jpg"
image bg kronii = "images/kronii.png"
image bg room = "images/bg room.png"
image bg UA = "images/bg UA.jpg"
image bg doors = "images/bg doors.jpg"
image bg yakuza = "images/bg yakuza.jpg"
image bg texasAM = "images/bg texasAM.jpg"
image bg roblox = "images/bg roblox.jpg"
image bg bGate = "images/bg bGate.jpg"
image bg smash = "images/bg smash.png"
image bg league = "images/bg league.jpg"
image bg birthday = "images/bg birthday.jpg"
image bg casino = "images/bg casino.jpg"
image bg casino wheel = "images/bg casinoWheel.jpg"
image gator = "images/gator.png"

# friends
image char kev = "images/kev.png"
image char abot happy = "images/drawings/abot_happy.png"
image char abot normal = "images/drawings/abot_normal.png"
image char charley = "images/drawings/charley.png"
image char elena = "images/drawings/elena.png"
image char jasmine angry = "images/drawings/jasmine_angry.png"
image char jasmine dead = "images/drawings/jasmine_dead.png"
image char jasmine wink = "images/drawings/jasmine_wink.png"
image char joshua = "images/drawings/joshua.png"
image char sebastian = "images/drawings/sebastian.png"
image char chris open = "images/drawings/slide_open.png"
image char chris smile = "images/drawings/slide_smile.png"
image char sofia = "images/drawings/sofia.png"
image char sofia1 = "images/drawings/sofia1.png"
image char sofia2 = "images/drawings/sofia2.png"
image char stubs normal = "images/drawings/stubs1.png"
image char stubs yap = "images/drawings/stubs2.png"
image char tofu = "images/drawings/tofu.png"
image char shaun = "images/drawings/shaun.png"


# transform
transform size05:
    zoom 0.5

transform size75:
    zoom 0.75

transform size12:
    zoom 1.20

transform size15:
    zoom 1.5

transform size175:
    zoom 1.75

transform size2:
    zoom 2

transform size25:
    zoom 2.5

transform center:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)

transform left:
    anchor (0.5, 0.5)
    pos (0.2, 0.5)

transform right:
    anchor (0.5, 0.5)
    pos (0.8, 0.5)

transform bottom:
    anchor (0.5, 0.5)
    pos (0.5, 0.6)

default count = 0
default art = 0
default door = False

default joshDoor = False
default abotDoor = False
default charleyDoor = False
default elenaDoor = False
default jasmineDoor = False
default sebastianDoor = False
default chrisDoor = False
default sofiaDoor = False
default stubsDoor = False
default tofuDoor = False
default shaunDoor = False
default kevinDoor = False

default ending = False
default doneGoodEnding = False
default doneBadEnding = False
default endCount = 0
default casino = 0

# The game starts here.
label start:
    # Ina x Anthony scene
    # shows cherry blossom scene
    scene bg cherryBlossom at size15, center
    with fade

    a "What the?! Where am I?"

    a "Did I... get isekai'ed?"

    a "Am I in... Japan?! Cherry Blossoms?! S-Sugoi.."

    "\"No, silly. You didn't get isekai'ed. Teehee.\""

    a "Who are you?!"

    "\"It's me, silly~\""

    show ina pose at size175, center
    with dissolve 

    play sound "wah.mp3"
    play music "piano1.mp3" volume 0.6 loop

    i "Wah! It's your beloved oshi, Ninomae Ina'nis~"

    a "I-Ina?? Wait, am I dreaming?! It better not be!"

    i "You always say the most silliest things."

    i "Come on, let's go on our date that you promised."

    a "That I promised??"

    i "Yep! Come on, let's go!"

    "Ina grabs and lifts you up from her tentacles."

    a "Ahh!"
    stop music fadeout 1.0
    hide ina pose

    show bg cafe at center
    with fade
    
    play music "cafe.mp3" volume 0.2 fadein 1.0 loop

    "Ina takes you to her favorite cafe and the two of you are waiting in line to order."

    "{i}I can't believe this is a date with my oshi. Oh my god, I need to calm down.{/i}"

    "{i}I can feel my heart going doki doki!{/i}"

    show ina stand regular at center, size2
    with dissolve

    i "Hey Anthony, are you doing okay?"

    a "Y-Yea, just can't believe that I'm seeing you in real life and that we're going on a date."

    i "Awee, am I that pretty to you?"

    "{i}No comment...{/i}"

    i "Anyways, do you already know what to order?"

    a "O-Oh, not yet!"

    "You take a look at the menu."

    "{i}Hmm, let's see...{/i}"

    "\"NEW Burger King Foot Lettuce Juice\""

    "\"Sweaty Prison Bathwater Special\""

    "\"Exclusive Straight Gasoline\""

    "{i}Man, what the fuck?! What are these cringey ass Gen Z drinks?!{/i}"

    "\"Dr. Pepper\""

    "{i}That is the most normal drink out of everything, so I'm just gonna get that.{/i}"

    a "I'm just gonna stick to Dr. Pepper."

    i "Okay!"

    "A waiter calls on you two to order."

    hide ina stand pose with dissolve
    pause 0.12

    show waiter at center, size175
    with dissolve 

    w "Hello... how may I take your order?"

    "{i}What the? That's a real fucking dude! Thought it was going to be an anime waifu.{/i}"
    "{i}He sounds hella monotone too. Bro does not want to be here at all.{/i}"
    pause 0.12
    show waiter at left, size175
    show ina stand regular at right, size2
    with dissolve 

    play sound "wah.mp3"
    i "Wah! I will like to order a Dr. Pepper for my boyfriend!"

    w "Okay... one Dr. Pepper coming up..."

    "{i}B-B-B-Boyfriend?!?!?!{/i}"

    i "As for me, I will like to order Dr. Oopsie."

    w "Okay... one Dr. Oopsie coming up..."

    "{i}Dr. Oopsie? Isn't that just Dr. Pepper?"

    "Ina looks at me with a grin."

    hide waiter 
    hide ina stand regular
    with dissolve
    pause 0.12
    show ina pose at center, size2
    with dissolve

    i "I bet you just thought \"Dr. Oopsie? Isn't that just Dr. Pepper?\""

    i "And noooo, it is not the same at all!"

    a "How could you tell I was thinking that? Was it on my face?"

    i "I just had a hunch, that's all. After all, we've been together for almost 64 years."

    "{i}64 years?!?! Then why do I still look the same???{/i}"

    "{i}Maybe my Asian genetics are kicking in.{/i}"

    i "You look surprised. Then again, 64 years is a long time, isn't it?"

    i "Anyways, let's find a seat together, okay?"

    hide ina standing regular with dissolve

    show bg black with fade

    "You both grabbed your drinks and had a chat together."

    "You tried your hardest to keep your cool and kept the conversation going."

    "Ina asked where you wanted to go for the date."

    "You decided..."
    
    # bookstore, movies
    # ax'em, violet evergarden movie, Paimon The Movie, EDP The Documentary: How I Wanted A Dozen Cupcakes
    menu:
        "Art Museum":
            stop music fadeout 1.0
            jump artMuseum

        "Movie Theater":
            stop music fadeout 1.0
            jump movie
    

    label artMuseum:
        "You looked up \"Most Popular Tourist Art Museum\" on ChatGPT and went for the first one it said."
        show bg art at center
        with fade

        "{i}So, this is Mr. Worldwide\'s Museum.{/i}"

        show ina stand art at size2, bottom
        with dissolve

        i "Oh my god, is that AzurayV0's art piece?!?! I need to take note of his art techniques!"

        hide ina stand art with dissolve

        "Ina immediately rushes over to an art piece and grabs a notepad and a pencil from her shoulder bag."

        a "Woah there, no need to rush!"

        "You gave a small laugh at her staring intensely at one of the art pieces and writing notes."

        a "Also, when did you change your outfit??"

        i "..."

        "{i}I guess she's too focused on the art piece.{/i}"

        "{i}Maybe I should explore around while I wait for her.{/i}"

        show bg black with fade

        "Some time later."

        show bg art with fade

        "{i}This is such a skibidi art. Peak, some might say.{/i}"

        "You heard footsteps coming from behind you."

        show ina stand art at size2, bottom
        with dissolve

        i "There you are! I was looking all over for you!"

        "Ina is out of breath like she just ran a marathon."

        a "Oh, sorry. You seemed so focused on the art that I figured I should walk around for a bit."

        i "I mean... it was true that I was.. hyperfixated on THE AzurayV0's Art Piece."

        i "H-Hold on, let me... catch my breath."

        hide ina stand art with dissolve

        "Ina breathes in deeply."

        i "Mmmh..."

        "Then she breathes out."

        i "Whewwww..."

        show ina stand art at size2, bottom
        with dissolve

        i "There! Much better!"

        i "Where was I again?"

        a "Uhh, something about Azur-"

        i "Oh right! Yes, I\'ve been following him ever since I was a child at this point!"

        i "Which, you should most absolutely definitely check out his instagram and twitter @azuray_illust!"

        i "Ahem."

        "{i}She must be a huge of this guy.{/i}"

        i "Anyways, enough about him."

        i "I am sorry for getting distracted. It was supposed to be our date but I went off doing my own thing."

        a "No, no, it\'s okay! I\'m happy to see that you like the place that I chose."

        i "Of course! Why wouldn\'t I? Everywhere I go with you is a place I will forever remember."

        a "W-W-Wah?"

        "You blushed when she said the most corniest line ever."

        play sound "wah.mp3"

        i "Wah?"

        a "I-I-I accept your apology."

        i "Yatta!"

        hide ina stand art with dissolve

        "Ina goes to your side and grabs a hold of your arm, hugging it with her face." 

        i "Eehee~"

        "You two went on exploring around the art museum until it was time to close."
        
        $ art = 1
        
        jump endDate

    label movie:
        show bg movie lobby with fade
        show ina stand regular at size2, center
        with dissolve

        play music "cafeBG.mp3" volume 0.4 loop

        i "Oooo, a movie! I haven't been to one in a while."

        a "Yea, I had a hunch too, you see."

        "You grinned at her."

        i "I see what you did there."

        "Ina grinned back."

        i "Let's see if your hunch will pick a movie that you want to show me."

        a "No worries! I will have you know I watched all the movies that ever existed in this world."

        "You definitely did not."

        a "Watch this!"

        "You looked at the Now Playing section."

        menu:
            "My Name is Paimon And I Became The Most Overpowered Character The Movie":
                $ count = 1
                jump movieEnd
            "Violet Evergarden: The Movie":
                $ count = 2
                jump movieEnd
            "Ax'Em":
                $ count = 3
                jump movieEnd
            "EDP The Documentary: How I Wanted A Dozen Cupcakes":
                $ count = 4
                jump movieEnd
            "My Hero Academia: Guide To Being Plus-Ultra":
                $ count = 5
                jump movieEnd

        label movieEnd:
            stop music
            hide ina stand regular with dissolve
            show bg black with fade
            if count == 1:
                "You and Ina just watched \"My Name is Paimon And I Became The Most Overpowered Character The Movie\""

                "It was an interesting story but it was too bland. Ina felt the same way."

                show bg movie lobby with fade
                
                play music "cafeBG.mp3" volume 0.4 loop

                show ina stand regular at center, size2
                with dissolve

                i "Hmm... it wasn't too bad but it wasn't too great either."

                a "Yea, I agreed. I am gonna put it in MAL as 6/10."

                a "I did like how Paimon was eating Timmy\'s birds as emergency food but it got too repetitive."

                i "I felt the same way. I wish it had more action scenes and their transitions were like slideshows too."

            elif count == 2:
                "You and Ina just watched \"Violet Evergarden: The Movie\""

                "All you can think of when watching the movie was..."

                "{i}Peak Cinema{/i}"

                show bg movie lobby with fade

                play music "cafeBG.mp3" volume 0.4 loop

                show ina stand regular at center, size2
                with dissolve

                i "That was..."

                i "The best movie I've ever saw! I felt like cried every second!"

                a "Same here! It was too emotional for me, seeing Violet grow and understand her feelings for Major."

                i "It truly felt like a romantic movie. I couldn't stop holding your hand."

            elif count == 3:
                "You and Ina just watched \"Ax'Em\""

                "{i}This is it! This is peak!{/i}"

                show bg movie lobby with fade

                play music "cafeBG.mp3" volume 0.4 loop

                show ina stand regular at center, size2
                with dissolve

                i "That was quite... interesting..."

                i "I don't even know what to say."

                "You can see Ina visibly confused and disgusted at the same time."

                a "What do you mean?! This is peak!"

                i "I mean if you like it so much... I guess?"


            elif count == 4:
                "You and Ina just watched \"EDP The Documentary: How I Wanted A Dozen Cupcakes\""

                show bg kronii at size2
                
                play sound "vine-boom.mp3"

                "Yea, nah. Why the fuck you chose that?"

                "You saw Ina leave the movie theater in a hurry and you followed her."

                hide bg kronii

                show bg movie lobby with fade

                play music "cafeBG.mp3" volume 0.4 loop

                show ina stand regular at center, size2
                with dissolve

                i "..."

                a "..."

                i "..."

                a "..."

                "You both stood there, awkwardly and silent."

                i "..."

                a "..."
                
                i "I feel... weirded out by that."

                i "The fact that you chose that mean something, doesn't it?"

                a "I-I swear I didn't know!"

                i "Sure..."

                i "Just... never pick that movie, okay? I will forgive you this time."

                a "Yes, I will never pick that movie ever again!"

                i "Sounds good! Hehe~"
            
            elif count == 5:
                "You and Ina just watched \"My Hero Academia: Guide To Being Plus-Ultra\""

                "{i}That was so mid.{/i}"

                "{i}But apparently, Ina loved it so much based on her reactions.{/i}"

                show bg movie lobby with fade

                play music "cafeBG.mp3" volume 0.4 loop

                show ina stand regular at center, size2
                with dissolve

                i "That was such a good movie!"

                a "Eh.. I think it was mid."

                i "MID??"

                "Ina was shocked to hear your response."

                i "That is not very Plus-Ultra of you, I will have you know."

                i "When Deku was punching enemies with his Ohio State University Smash, I can just feel his determination, you know?"

                a "Y-Yea.."

                "{i}I have no clue what she is talking about but as long as she is having fun, I don\'t mind seeing this side of her."
            jump endDate

        label endDate:
            stop music
            hide ina stand with dissolve
            show bg sunset with fade
            show ina pose at center, size175
            with dissolve

            i "I had a fun time together!"

            if (count == 3 or count == 4):
                i "At least... from only the good parts."

            elif art == 1:
                "{i}I guess her clothes went back to normal.{/i}"

            i "I am getting a bit tired, let\'s go home together and rest."

            i "Tomorrow is my first stream as the Amiami Ambassador, so I can\'t wait for that!"

            a "Yea, I agree. I am tired to-"

            "{i}Wait, home? Together?{/i}"

            "{i}Am I still dreaming??{/i}"

            "{i}Wait, Amiami Ambassador too?! How much did I miss?!{/i}"

            "\"Anthony!\""

            "{i}Oh, is Ina calling me?{/i}"

            a "Yes?"

            i "Hm?"

            a "Did you say something?"

            i "I don't think so?"

            "\"Anthony!\""

            "{i}There it is again!{/i}"

            i "Are you okay, Anthony?"

            "\"Anthony!!\""

            "{i}If Ina isn't calling me, then who i-{/i}"

            jump wakeUp

        label wakeUp:
            hide ina stand regular
            show bg black
            "\"Anthony! Wake up!\""

            "{i}I fucking knew I was dreaming!!{/i}"

            show bg room with fade

            "You slowly open your eyes to your bright ass room on your bed and sees a figure standing next to you."

            show char kev at bottom, size25
            with dissolve

            Kevin "Fucking finally bro, I\'ve been trying to call out your name."

            a "Wah?"

            Kevin "Everyone is waiting for you! Come on!"

            a "Everyone? Who?"

            Kevin "Just see them yourselves! I gotta go!"

            hide char kev with dissolve

            "Kevin leaves your room in a hurry."

            "You start to realize that everything with Ina was all just a dream."

            "{i}I knew it was too good to be true but I had hope!! Sadge.{/i}"

            "You gave yourself some time to get up and figure out what is going on downstairs."

            show bg black with fade

            "{i}Huh? Why is it so dark here?{/i}"

            "{i}Where is the light switch again?{/i}"

            "As you make your way downstairs in the dark, you wonder where Kevin is at."

            a "You could've at least turn on the lights, man!"

            "The moment you took another step..."

            play sound "stairsFall.mp3"

            "You fell down the stairs like an idiot."

            a "OWWWW!! WHAT WAS THAT??!?!"

            stop sound

            a "Thank god I was near the bottom! I could've died, Kevin!!"

            a "Where the fuck are you at, man?! This ain't a prank anymore!"

            "The moment you looked up from the ground..."

            label doors:


                if (not door):

                    show bg doors at center

                    "It was as if a bunch of doors suddenly appeared in your view of vision."

                    "You looked around and it is just endless doors in the vast."

                    "Doors that have nothing in them. At least, that is what you think."

                    "You decided it is better to do something than to wait on no one."

                    "You selected a few doors to choose from and hope one leads to the exit."

                elif (doneGoodEnding or doneBadEnding):

                    show bg doors at center
                    hide char kev
                    with fade

                    "{i}What the?!{/i}"

                    "{i}I guess I really am back here.{/i}"

                    "{i}But like, how do I get to the other ending?{/i}"

                    "{i}Do I just-{/i}{w=0.4}{nw}"

                    $ ending = renpy.random.choice([False, True])

                    if (ending):

                        jump goodEnding

                    else:

                        jump badEnding
                
                elif (joshDoor and abotDoor and charleyDoor and elenaDoor and jasmineDoor and sebastianDoor and chrisDoor and stubsDoor and tofuDoor and shaunDoor and kevinDoor):
                    
                    show bg doors at center
                    with fade
                    
                    a "I went through all the doors and still no exit!"

                    a "Bro, I am going to crash out."

                    a "I swear if I have to go through one more door and find nothing!"

                    a "I am going to-{w=0.6}{nw}"

                    $ ending = renpy.random.choice([False, True])

                    if (ending):

                        jump goodEnding

                    else:

                        jump badEnding
                
                else:
                    show bg doors at center
                    with fade
                    "You find yourself back where you started."
                
                $ door = True;

                label menu1:
            
                    menu:
                        "Door 1" if (not joshDoor):
                            $ joshDoor = True
                            jump JoshuaR
                        "Joshua" if (joshDoor):
                            jump JoshuaR

                        "Door 2" if (not abotDoor):
                            $ abotDoor = True
                            jump ABotR
                        "ABot" if (abotDoor):
                            jump ABotR

                        "Door 3" if (not charleyDoor):
                            $ charleyDoor = True;
                            jump CharleyR
                        "Charley" if (charleyDoor):
                            jump CharleyR

                        "Door 4" if (not elenaDoor):
                            $ elenaDoor = True
                            jump ElenaR
                        "Elena" if (elenaDoor):
                            jump ElenaR

                        "Door 5" if (not jasmineDoor):
                            $ jasmineDoor = True
                            jump JasmineR
                        "Jasmine" if (jasmineDoor):
                            jump JasmineR
                        
                        "Door 6" if (not sebastianDoor):
                            $ sebastianDoor = True
                            jump SebastianR
                        "Sebastian" if (sebastianDoor):
                            jump SebastianR

                        "Next Page" :
                            jump menu2

                    label menu2:

                        menu:

                            "Door 7" if (not chrisDoor):
                                $ chrisDoor = True
                                jump ChrisR
                            "Christian" if (chrisDoor):
                                jump ChrisR

                            "Door 8" if (not sofiaDoor):
                                $ sofiaDoor = True
                                jump SofiaR
                            "Sofia" if (sofiaDoor):
                                jump SofiaR
                            
                            "Door 9" if (not stubsDoor):
                                $ stubsDoor = True
                                jump StubsR
                            "Stubs" if (stubsDoor):
                                jump StubsR

                            "Door 10" if (not tofuDoor):
                                $ tofuDoor = True
                                jump TofuR
                            "Tofu" if (tofuDoor):
                                jump TofuR

                            "Door 11" if (not shaunDoor):
                                $ shaunDoor = True
                                jump ShaunR
                            "Shaun" if (shaunDoor):
                                jump ShaunR
                            
                            "Door 12" if (not kevinDoor):
                                $ kevinDoor = True
                                jump KevinR
                            "Kevin" if (kevinDoor):
                                jump KevinR

                            "Previous Page" : 
                                jump menu1

            label JoshuaR:

                show bg black with fade

                play sound "joshuaDomainExpansion.mp3"

                "\"Domain Expansion...\""

                a "NANI?!"

                "\"Unlimited Cock Works.\""

                show char joshua at center, size05
                with fade
                stop sound fadeout 6.0
                Joshua "What\'s good, Anthony?"

                window hide
                
                play sound "/audio/voices/joshua.mp3" volume 8.5
                
                pause 15.0
                
                stop sound

                hide char joshua
                show bg black
                with dissolve

                "After hearing his message, everything went black."

                jump doors
            
            label ABotR:

                show bg UA with fade

                a "The UA Building? I must be in hell if I am seeing this."

                "\"Plus Ultra! Am I right?\""

                show char abot happy at center, size15

                play sound "/audio/voices/abot.mp3" volume 6.0
                ABot "Greetings! {w=1.5}{nw}"
                window hide

                pause 6.23

                show char abot normal at center

                pause 1.27

                stop sound

                hide char abot happy

                show bg black

                with dissolve

                "After hearing his message, everything went black."

                jump doors

            label CharleyR:

                show bg yakuza
                show char charley at center, size15
                with fade

                Charley "Yoooo, is that Anthony??"
                window hide

                play sound "/audio/voices/charley.mp3" volume 3.0

                pause 45.0

                stop sound

                hide char charley

                show bg black

                with dissolve

                "After hearing his message, everything went black."

                jump doors

            label ElenaR:

                show bg texasAM
                show char elena at center, size15, bottom
                with fade

                Elena "happy birthday Anthony! i hope you have the best day ever!!!! (=⌒‿‿⌒=)"

                Elena "p.s. you\'re old now, hahaha grandpa"

                hide char elena

                show bg black

                with dissolve

                "After hearing her message, everything went black."

                jump doors

            label JasmineR:

                show bg roblox
                show char jasmine wink at center
                with fade

                Jasmine "Hey there, buddy!"
                window hide

                play sound "/audio/voices/jasmine.mp3" volume 7.0

                pause 8.65
                
                show char jasmine angry at center

                pause 5.4

                show char jasmine dead at center

                pause 4.9

                stop sound

                hide char jasmine

                show bg black

                with dissolve

                "After hearing her message, everything went black."

                jump doors

            label SebastianR:

                show char sebastian
                with fade

                Sebastian "Wassup, bro?"
                window hide

                play sound "/audio/voices/sebastian.mp3" volume 2.0

                pause 28.0

                stop sound

                hide char sebastian

                show bg black

                with dissolve

                "After hearing his message, everything went black."

                jump doors

            label ChrisR:

                show char chris open at center, size15
                show bg bGate
                with fade

                Christian "Yoooooo, follow me on Slide6521 on Twitch and Youtube!"
                window hide

                play sound "/audio/voices/slide_1.mp3" volume 2.5

                pause 29.0

                stop sound

                play sound "/audio/voices/slide_2.mp3" volume 2.0

                Christian "Happy Birthday, Anthony! {w=3}{nw}"

                stop sound

                hide char sebastian

                show bg black

                with dissolve

                "After hearing his message, everything went black."

                jump doors

            label SofiaR:

                show char sofia at center
                with fade

                Sofia "Heh, you fell for my trap."
                window hide

                play sound "/audio/voices/sofia.mp3"

                pause 6.3

                show char sofia2 at center

                pause 0.9

                show char sofia1 at center

                pause 0.83

                show char sofia2 at center

                pause 0.4

                show char sofia1 at center

                pause 0.36

                show char sofia2 at center

                pause 0.79

                show char sofia1 at center

                pause 0.84

                show char sofia2 at center

                pause 0.82

                show char sofia1 at center

                pause 0.44

                show char sofia2 at center

                pause 1.0

                show char sofia1 at center

                stop sound

                hide char sofia

                show bg black

                with dissolve

                "After hearing her message, everything went black."

                jump doors

            label StubsR:

                show char stubs normal at center, size12
                show bg fiesta at center
                with fade

                play sound "/audio/voices/stubs.mp3" volume 2.0

                pause 6.7

                show char stubs yap

                pause 1.1

                show char stubs normal

                pause 1.65

                show char stubs yap

                pause 6.96

                show char stubs normal

                pause 4.3

                stop sound

                hide char stubs normal

                show bg black

                with dissolve

                "After hearing her message, everything went black."

                jump doors
            
            label TofuR:

                show char tofu at center
                with fade

                play sound "/audio/voices/tofu.mp3"

                pause 5.0

                stop sound

                hide char tofu

                show bg black

                with dissolve

                "After hearing her message, everything went black."

                jump doors

            label ShaunR:

                show bg smash at center
                show char shaun at center
                with fade

                play sound "/audio/voices/shaun.mp3" volume 3.0

                pause 35.8

                stop sound

                hide char shaun

                show bg black

                with dissolve

                "After hearing his message, everything went black."

                jump doors

            label KevinR:
                
                show bg league at center
                show char kev at bottom, size25
                with fade

                play sound "/audio/voices/kevin.mp3" volume 5.0

                pause 84.0

                stop sound

                hide char kev

                show bg black

                with dissolve

                "After hearing his message, everything went black."

                jump doors

            label goodEnding:

                if (not doneGoodEnding):

                    show bg black

                    "Before you could finish your sentence, you immediately got teleported out of the doors room."

                    show bg room with fade

                    "{i}Am I... back in my room?{/i}"

                    "{i}Like for real for real?{/i}"

                    play sound "doorKnock.mp3"

                    pause 1.0

                    "You heard a knock on your door."

                    "You proceed to walk to the door and slowly opened it."

                    show char kev at bottom, size25
                    with dissolve

                    Kevin "Yoo, good morning, man!"

                    Kevin "You seem like you didn\'t sleep good."

                    a "Yea... I had the most weirdest dream."

                    Kevin "Tell me about it."

                    Kevin "Anyways, you should head downstairs, everyone is waiting for you to celebrate your birthday."

                    a "Everyone?"

                    "You had a slight deja vu about that."

                    a "Bet, I\'ll be there soon."

                    hide char kev with dissolve

                    "You went to your closet and changed out of your clothes."

                    show bg black with fade

                    "You head downstairs and see your group of friends together."

                    show bg birthday with fade

                    ABot "Yooo chat?!?! Is this real?!?!"

                    Charley "That\'s my goat!"

                    Elena "Oh it\'s Anthony."

                    Jasmine "Hi Anthony!"

                    Joshua "Wassup, dude!"

                    Kevin "Took you long enough!"

                    Sebastian "He\'s here!"

                    Shaun "Our eyes met! That must mean we have to battle! I choose you, Typhlosion!"

                    Christian "Yo Anthony, did you follow Slide6521?"

                    Sofia "Hi Anthony!"

                    Stubs "Salutations, Anthony."

                    Tofu "Hi Anthony!"

                    "You smiled when you saw all of your friends are waiting for you."

                    a "Hi everyone! Thanks for coming!"

                    show bg black with fade

                    "Good Ending..."

                    show char kev at bottom, size25
                    with dissolve

                    if (not doneBadEnding):

                        Kevin "HA, I BET YOU DIDN\'T KNOW THERE WAS A BAD ENDING."

                        Kevin "I bet you\'re dying to know how to get all of the endings."

                        Kevin "Unfortunately for you, I am tired to code anymore so I have just a bad ending."

                        Kevin "The only way to get to the bad ending is..."

                        Kevin "LOSING YOUR 50/50"

                        Kevin "HAHAHAHA, I\'M SO EVIL."

                        Kevin "Yes, it means you won your 50/50 for this ending."

                        Kevin "Here, I will help you out on getting there."

                    $ doneGoodEnding = True

                    $ endCount = 1

                    jump doors

                else:

                    jump final


            label badEnding:

                if (not doneBadEnding):

                    show bg casino with fade

                    play music "casino.mp3" loop

                    a "Come on come on!"

                    "You just bet all of your life savings into red."

                    "You watched the ball go around the wheel, hoping it lands on red."

                    "As the ball is coming close to the red..."

                    "It landed on black right next to it."

                    "You just lost $5000 and have nothing left."

                    show gator at center
                    with dissolve

                    g "Hey man. I can\'t stop seeing your pathetic self betting your life away, even tho you already did."

                    g "Just stop and go home already."

                    a "No! I still got one more chance!"

                    g "One more? You have no money, no bitches, no career, what else do you have?"

                    a "No! You\'re wrong!"

                    a "I still got my house, my figurines, my half sandle, and my half of a penny."
                    
                    g "Oh? You sure about that, buddy? Kekekeke!"

                    "The Gator Guy laughed as he sees you desperately bet on anything."

                    a "Yes! And I will bet on..."

                    menu:
                        "Red":

                            $ casino = 0
                        
                        "Black":

                            $ casino = 1

                    if (casino == 0):

                        a "Red!"

                    else:

                        a "Black!"

                    g "Let\'s see it."

                    hide gator with dissolve
                    show bg casino wheel with fade

                    "The dealer in front of you spins the wheel."

                    "Your life depends on this."

                    "You stare at the ball intensely, sweating from the stress of it going wrong."

                    "The ball is going around and around the wheel."

                    "You can feel your heartbeat racing fast everytime it gets slower and slower."

                    "The ball can drop at any moment."

                    "As soon as the ball come to a stop..."

                    if (casino == 0):

                        "It landed on black."

                    else:

                        "It landed on red."

                    a "I-I lost...?"

                    show bg casino with fade
                    show gator at center
                    with dissolve

                    g "HAHAHAHAHAHA! YOU JUST LOST YOUR ENTIRE LIFE!"

                    g "NOW YOU HAVE"

                    play sound "vine-boom.mp3"
                    g "NO MONEY"

                    play sound "vine-boom.mp3"
                    g "NO BITCHES"

                    play sound "vine-boom.mp3"
                    g "NO CAREER"

                    play sound "vine-boom.mp3"
                    g "NO HOUSE"

                    play sound "vine-boom.mp3"
                    g "NO FIGURINES"

                    play sound "vine-boom.mp3"
                    g "NO HALF SANDLE"

                    play sound "vine-boom.mp3"
                    g "AND NO HALF OF A PENNY!!"

                    g "HAHAHAHA!!"

                    "{i}I can\'t believe I lost it again...{/i}"

                    g "Alright buddy, it is time for you to live in the dumpster."

                    "The Gator Guy tries to push you out."

                    a "NO!!"

                    "You whipped out your Glock 17 and everyone sees it and starts running away."

                    g "Oh? You don\'t want to see what happens if you fire that thing."

                    a "Ha? Hahahaha... I\'M NOT SCARED OF THIS THING. GIVE ME BACK MY MONEY RIGHT NOW."

                    g "Hmm..."

                    g "No."

                    a "I WILL SHOOT THIS GUN."

                    g "Nuh-uh."

                    a "YEA?? WATCH ME."

                    stop music

                    "You point the gun at your head."

                    play music "disturbingThePeace.mp3"

                    a "PERSONA!!{w=1.0}{nw}"

                    hide gator
                    show bg black
                    stop music
                    play sound "gunshot.mp3"

                    "You shot the gun at your head, thinking Orpheus will come out and get your money back."
                    "But... it didn\'t turn out to be what you expected."

                    show char kev at bottom, size25
                    with dissolve

                    if (not doneGoodEnding):

                        Kevin "HA LOLOLOLOL YOU GOT THIS FOR THE FIRST TRY?!?!?!"

                        Kevin "You must suck on your 50/50 LOLOLOL"

                        Kevin "But yes, you basically just lost your 50/50 on this ending."

                        Kevin "I bet you\'re dying to know how to get all of the endings."

                        Kevin "Unfortunately for you, I am tired to code anymore so I have just a good ending."

                        Kevin "The only way to get to the good ending is..."

                        Kevin "WINNING YOUR 50/50"

                        Kevin "HAHAHAHA, I\'M SO EVIL."

                        Kevin "Here, I will help you out on getting there."

                        $ doneGoodEnding = True

                        $ endCount = 2

                        jump doors

                    else:
                        jump final

                label final:

                    show char kev at bottom, size25
                    show bg black
                    with fade

                    Kevin "Looks like you found all the endings!"

                    Kevin "You finally lost and won your 50/50! Yipee!"

                    Kevin "I bet it was just a couple of tries to get here but well done."

                    Kevin "You have officially beaten this game."

                    Kevin "Hope you enjoyed it! I know you said you didn\'t like secrets."

                    Kevin "But every now and then won\'t hurt, right?"

                    Kevin "Plus, this was practice for me to create the actual visual novel."

                    Kevin "Again, hope you enjoyed the game and hope you enjoyed your birthday."

                    return



   
