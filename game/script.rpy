# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define q = Character("Quiel", color="#c88c25")
define k = Character("Karina", color="#809dec")
define y = Character("You", color="#FFFFFF")
default salve_project = True
default karina_route = False
default goodend = True
default chosen_menu_choices = [ ]
## karina resizing moment
image karina neutral: 
    "images/chars/karina neutral.png" 
    zoom 0.4
image karina bigsmile: 
    "images/chars/karina bigsmile.png" 
    zoom 0.4
image karina slight smile: 
    "images/chars/karina slight smile.png" 
    zoom 0.4
image karina angry: 
    "images/chars/karina angry.png" 
    zoom 0.4
image karina lookdown: 
    "images/chars/karina lookdown.png" 
    zoom 0.4
image karina confused: 
    "images/chars/karina confused.png" 
    zoom 0.4
image karina bigsmile frozen: 
    "images/chars/karina frozen.png" 
    zoom 0.4
image karina dangerous: 
    "images/chars/karina dangerous.png" 
    zoom 0.4
#quiel pic moment
image quiel happy:
    "images/chars/quiel happy.png"
    zoom 0.4
image quiel concerned:
    "images/chars/quiel concerned.png"
    zoom 0.4
image quiel confused:
    "images/chars/quiel confused.png"
    zoom 0.4
image quiel explain:
    "images/chars/quiel explain.png"
    zoom 0.4
image quiel tehe:
    "images/chars/quiel ehe.png"
    zoom 0.4
image quiel nervous:
    "images/chars/quiel nervous.png"
    zoom 0.4
image quiel proud:
    "images/chars/quiel proud.png"
    zoom 0.4
image quiel thinking:
    "images/chars/quiel thinking.png"
    zoom 0.4
image quiel shocked:
    "images/chars/quiel shocked.png"
    zoom 0.4
image quiel lmfao:
    "images/chars/quiel lmfao.png"
    zoom 0.4
image quiel relieved:
    "images/chars/quiel relieved.png"
    zoom 0.4
#mga office things
image barometer:
    "images/scenes/1280x720/displayable 400x400/barometer.png"
    zoom 0.6
image ra:
    "images/scenes/1280x720/displayable 400x400/ra.png"
    zoom 0.6
image text:
    "images/scenes/1280x720/displayable 400x400/text.png"
    zoom 0.2
image emergency kit:
    "images/scenes/emergency kit.png"
    zoom 0.6
image first aid kit:
    "images/scenes/first aid kit.png"
    zoom 0.75
image radio:
    "images/scenes/1280x720/radio.png"
    zoom 0.5


# The game starts here.
    
label start:
    play music "audio/bgm/dark tone bgm.ogg"
    scene black
    "Did you know that you can press space or click anywhere to advance the dialogue in a visual novel?"
    menu:
        "Is this your first time playing a visual novel?" 
        "Yes":
           jump yestutorial

        "No":
           jump notutorial

label yestutorial: 
    "If you are reading this, it means you have selected yes."
    "This is a visual novel, an interactive form of storytelling. Your choice may or may not matter over the course of the story, but in this visual novel, it does."
    "You can click on the BACK button to go back to the previous dialogue."
    "You can click on the HISTORY button to open it, which shows you the recent dialogues in case you missed something."
    "You can click on the SKIP button to skip any dialogue you have already seen before, it automatically deactivates when you reach new dialogues or when a choice appears."
    "You can click on the AUTO button to automatically move to the next dialogue after a delay."
    "You can click on the SAVE or LOAD buttons to go to the save screen to save your progress or load up a save."
    "The QUICKSAVE and QUICKLOAD buttons offer the same functions except without opening the save screen."
    "You can click on the SETTINGS to set your preferences, whether that be the volume of sounds or the speed of the text."
    "if you have any more questions about the controls, there is a HELP option in the main menu."
    jump maintutorial

label notutorial:
    "If you are reading this, it means you have selected no."
    "That's great! I won't have to explain to you much except to enjoy your stay."
    jump maintutorial

label maintutorial:
    "Remember to save often to not lose progress."
    "The choices that you make will directly influence the course of the story."
    #end of tutorial 
    jump act1bc

label act1bc:
    stop music
    scene bedroom
    play sound "audio/sfx/alarm clock.ogg"
    "???" "BEEP BEEP BEEP"
    "You awoke with a start, abruptly opening your eyes to see the time being quarter past nine on your alarm clock."
    "You press the snooze button."
    stop sound
    "You take a look at the date today."
    "It's the 23rd of June."
    y "It's still summer break."
    "You decide to go back to sleep."
    "But as soon as you were about to sleep, you remembered the reason why you set the alarm."
    y "AH!"
    play music "audio/bgm/bright bgm 1.ogg"
    "Quickly throwing the blanket aside, you got up to rush towards the bathroom, hastily turning on the faucet."
    scene dining room
    "Running down the stairs, you head through your dining room. You see your breakfast already served."
    "A plate with egg fried rice along with a note, saying that your parents will be out of town for now but they left you with breakfast and that they have restocked the fridge with enough food to last the time they will be gone. "
    "Although your parents are nearly always away from home due to the nature of their jobs, they still somehow find the time to make sure that you are okay and taken care of."
    "The thought that they found time for you in their busy schedules fills you with warmth."
    "Although your stomach was begging to be filled, time was running out. You only took a bite of your breakfast, promising to finish it when you got back and went out of your house."
    play music "audio/bgm/bright morning tone bgm.ogg" fadein 1.0
    scene hallway
    with fade
    show quiel happy
    with dissolve
    "???" "Hey!!! Slowpoke! You’re a bit late, don't cha think!"
    "You look towards the voice, and Quiel appears."
    "Grinning, he appears to be in a jovial mood that somehow never dies down."
    q "Karina's inside."
    show quiel tehe
    q "I think she's a teensy bit angry."
    "You grimace. Although Karina was your childhood friend, she did not discriminate when it came to her anger. Especially when it comes to people who do not stick to the plan."
    "Quiel skips inside, leaving the door open for you."
    hide quiel tehe
    scene classroom inside
    with dissolve
    show karina neutral
    with dissolve
    "???" "What took you so long?"
    play music "audio/bgm/dark tone bgm.ogg"
    "You feel the air stiffen from Karina's statement and from your peripheral vision, you see Quiel shrink in the corner finding the window more interesting to look at."
    "Afraid to meet her in the eye you look downwards."
    hide karina neutral
    y "Uh..."
    "You were afraid that this would happen, so you put on your best pleading face and looked her in the eye."
    show karina neutral at left
    k "Hmph."
    "Her expression was frozen as usual, but deep in her eyes you see.. Amusement?"
    "Was she finding this funny?"
    y "This.. is... a joke?"
    play music "audio/bgm/bright bgm 2.ogg"
    show karina slight smile at left
    "Her facade breaks and you see the corners of her lips curve up slightly. Using all the years you’ve spent knowing her, you conclude that she's laughing. "
    q "BWAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHAHAHAHAHAHAH HAHAHAHAHAHAHAHAHHAHAHAHAHAHAHAHAH"
    show quiel lmfao at right
    "And on the corner of the room, Quiel bursts out laughing, you realize that the reason why he looked away was because they planned the joke together."
    y "You can't joke like that!"
    y "You’re going to give me a heart attack at this rate."
    "You said half-heartedly. It's nice that they are getting along, after all you were the reason why two people of completely opposite personalities become groupmates."
    y "Okay, okay. Let's grab the project and get to Quiel's!"
    "You repeatedly pat Quiel to stop his laughing fit, and Karina moves toward the back of the room, looking at a cabinet filled with projects."
    hide quiel
    scene classroom back 
    with dissolve
    show karina confused at left
    with dissolve
    k "Which one is ours again?"
    "Feeling the cogs in your head turning, you remember that..."
    menu:
        "Your project was the..."
        "It's the Salve":
             k "Right."
             "She carefully takes a bottle from the cabinet, its medicinal contents slowly sloshing as she confirms that it was your group's."
             "She moves carefully so as to make sure to not knock over other projects with it."
             $ salve_project = True
        "It's the Lifesaver":
             k "Right."
             "She carefully takes a ring from the cabinet, its buoyancy was made obvious with the surprised gasp she made as she overshoots, nearly knocking over another project."
             "Her height makes it easy to grab your project."
             $ salve_project = False
    show quiel confused at right 
    q "Huh... Looks like its about to rain."
    scene sky heavy clouds
    with dissolve
    "Quiel looks above. Knowing his history of being usually correct about the weather, you decide to trust him."
    y "Did any of you bring umbrellas then?"
    k "I brought mine."
    show karina neutral at left
    show quiel tehe at right
    q "I-uh.. forgot mine."
    "Quiel sheepishly scratches his head and you shake your head in exasperation."
    k "That would be a problem."
    scene hallway dark with dissolve
    show karina neutral at left
    show quiel happy at right
    "You look over and see Karina pointing at the side of the hallway, leaning on the wall are two umbrellas."
    "One was yours and the other was Karina’s."
    "Unfortunately, the umbrellas are only big enough to fit two people under it. This meant that someone has to share their umbrella."
    "You decide that it would be you who would share."
    menu: 
        "Who should you share your umbrella with?"
        "Share with Karina":
            jump karinashare
        "Share with Quiel":
            jump quielshare

label karinashare:
   
    y "I can share with Karina. Quiel, you take mine instead."
    q "Righty-o."
    "Quiel grabs your umbrella and walks ahead."
    hide quiel
    with dissolve
    "Karina nods and you squeeze in with her under the umbrella."
    play music "audio/bgm/lamenting piano bgm.ogg" fadein 1.0
    scene karina share cg

    "The first few moments were without conversation, with only rain and footsteps breaking the silence." 
    "Eventually you decide to say something."
    y "So.. How's Aunt Odette?"
    "Her steps faltered for a moment."
    k "She...." 
    k "has seen better days."
    "She sighs, and you look down."
    k "I do not know how long I can keep this up."
    "Although her tone was flat, you can tell how tired she was."
    "She was always working part-time, even if it meant that she would be asleep during class, just so she could afford the medicine to ensure her mother survives the month."
    "But the fact that she was working did not spell the end of her academics, in fact-she was among the top scorers in the class. You often wonder how high she could go if she didn’t have to bear such a burden."
    k "However, as long as I am lucky this would be the ticket to solving my problem."
    "You look up and in her hands is a neon green lottery ticket." 
    "Immediately, you understand."
    y "That's right! If you manage to win it would be-"
    k "Enough for a lifetime."
    "Your eyes are drawn towards her hopeful face, and she tucks the ticket back in her pocket." 
    "With the mood lighter, you decide to talk about something else."
    y "What do you think of Quiel?"
    k "Quiel?"
    "She tilts her head imperceptibly, a sign that you’ve come to recognize that means she’s thinking."
    k "He is fine, just a bit... rambunctious, I suppose."
    k "Like a very excitable puppy - is how I would describe him."
    y "Oh, that's good then."
    k "Good how? The fact that he does not know how to shut up?"
    k "However, he does bring in energy that is sorely needed by our group, no offense but you are like a rock, and I am an ice block, hence it is nice to have someone be the flame."
    y "The fire huh..."
    y "Well in any case, it's always good to see you two get along."
    y "Especially since the two of you are like oil and water."
    k "Oil and water?"
    $ karina_route = True
    jump act2main
    

label quielshare:
    y "I'll share with Quiel."
    k "Alright."
    "Karina grabs her umbrella and walks ahead."
    hide karina
    q "Nice."
    "Quiel’s face lights up and he skips over to squeeze in with you under the umbrella."
    hide quiel
    play music "audio/bgm/dramatic piano bgm.ogg" fadein 1.0
    scene quiel share cg 
    with fade
    q "Cozy eh?"
    "He nudges you, and again, and again, and again..." 
    "And again..."
    y "Don't make me force you to share the umbrella with Karina"
    "And that causes Quiel to stop bugging you." 
    "But knowing him, this is just a temporary lull."
    q "Oh please don't, she's a bit scary."
    y "Scary? How so? She might appear cold but she's not THAT scary looking."
    q "To you maybe, but I'm not the childhood friend now am I?"
    q "She's just very hard to read I guess. I could never make her crack a smile."
    y "You do remember that you two pranked me a little while ago, yeah?"
    q "Yeah we did, but it was mostly me. She didn't budge at all unless I told her that it was YOU being pranked. Guess that's the only thing I can tell about her."
    "His face shifts into a knowing one."
    y "Don't even try."
    "You shoot him a glare, which he gave a small chuckle at."
    y "Well, its nice seeing you two get along."
    q "Get along? You must be kidding me. She's only been this friendly to me since last week." 
    q "Don't tell me you asked her to be nice to me?"
    y "No, but I was supposed to tell her that after today if she still gave you the cold shoulder."
    q "Ah, always the mediator, you are."
    "Eventually Quiel took control of the conversation, making the rest of the journey pass quickly with the seemingly endless gossip he has in store."
    $ karina_route = False
    jump act2main
    # ends of act 1 waah.

label act2main:
    play music "audio/bgm/neutrally happy.ogg" fadein 1.0 volume 0.6
    scene front house
    with fade
    show quiel happy
    q "WE'RE HERE!"
    y "And right on time too."
    "The wind and rain were slowly picking up, drenching your legs. You shivered due to the cold." 
    "Your eyes set upon a medium-sized house. It didn't have a gate, so you were unstopped when approaching the front door. After Quiel unlocks the door, you all enter his house."
    scene living room
    with dissolve
    "The power was out, as evidenced by the darkness."
    "As you step inside his house, you are greeted with a surprisingly modern interior. Right in front of the front door is the living room."
    "Your assumption that Quiel was well off was proven right as you saw a large flat screen TV and the most recent gaming console below it."
    "But that wasn't the only proof, his couches were also made of a really expensive type of fabric, which looked very comfortable."
    "You look through a window, the rain was pouring heavily. Silently, you wonder if the upcoming typhoon hit early."
    q "Oy..."
    q "Power seems to be out."
    show quiel happy at right
    q "Welp, the rain seems to be picking up. I've gotta check on something so stay comfy a'ight?"
    hide quiel happy 
    with dissolve
    "After saying those words, Quiel zooms out of the living room, leaving you and Karina to explore it by yourselves."
    k "Homely."
    "Karina looks towards a family picture of Quiel and his parents"
    "Quiel’s family situation was quite similar to yours, both of your parents being out of town for most of the time. However, you are unsure if his parents make time for their son."
    "Your eyes wandered about. Looking at the furniture, ascertaining that he really was wealthy-ish."
    "While you and Karina were just starting to explore the rooms, Quiel was done with whatever he was doing and sauntered in the room while carrying an FM radio."
    q "Okay, I’m back. Apparently the typhoon hit early—"
    y "What's this room for?"
    scene fancydoor
    with dissolve
    "You point towards a slightly fancier door, and Quiel moves over."
    q "Oh, that's dad’s office. He used to work from there."
    show quiel thinking at right
    show karina confused at left
    k "'used to'?"
    q "He's with the fishes now."
    show karina lookdown at left
    k "Oh..."
    k "My condolences..."
    show quiel shocked at right
    q "NONONO! Not that kind of 'with the fishes'!"
    show karina confused at left
    show quiel happy at right
    q "I mean he's on an island conducting a weather study or something."
    show karina neutral at left
    y "Ooooh, a weather study."
    y "So your dad's a meteorologist?"
    show quiel proud at right
    q "Yeah!"
    y "That explains a LOT of things."
    "Your mind wanders back into all those moments where Quiel was surprisingly knowledgeable about weather. All the pieces are coming together."
    q "You guys wanna go in?"
    k "Can we?"
    q "Of course!"
    scene office 
    with fade
    play music "audio/bgm/office exploration bgm.ogg" 
    "The door of the office creaked when Quiel opened it."
    "At first you saw darkness, but when Quiel turned on a flashlight, the contents of the room were revealed to you."
    jump officechoice

label officechoice:
    scene office with dissolve
    menu:

        set chosen_menu_choices
        "Curious, you go towards.."
        "The tools":
            jump tools
        "The open book":
            jump book
        "The bulletin board":
            jump board
       
    menu:
        
        set chosen_menu_choices
        q "Well, what else do you want to know about?"
        "I'm done looking around":
            jump imdone

label tools:
    "You point towards what looks to be some type of tool."
    show barometer at truecenter
    y "What's this?"
    show quiel explain at right
    q "Oh! That's a barometer, it's used to measure atmospheric pressure."
    show karina confused at left
    k "I thought that a sling psychrometer did that."
    q "That's a common misconception actually, what a sling psychrometer does is measures relative humidity instead."
    show karina neutral at left
    k "Oh."
    hide barometer
    y "Then what's this?"
    show quiel confused at right
    "You touch a box of things."
    show emergency kit at truecenter
    show quiel explain at right
    q "Oh that's an emergency kit! Like the name suggests, it's used to prepare for emergencies!"
    q "Its got some medical supplies, some canned goods, a flashlight and a radio!"
    q "What do you want to know about next?"
    jump officechoice

label book:
    "You walk towards an open book."
    y "Why does your father have a law book if he’s a meteorologist?"
    show quiel explain at right
    q "Well if you look closely, that’s actually a compilation of disaster risk reduction laws from many countries."
    q "Like for example..."
    show ra at truecenter
    "He flips through the book, stopping on a page labeled PHILIPPINES."
    q "This law, RA 10639, the law that mandated that service providers would issue a free SMS messages to warn people about the weather."
    q "Our country also has that!"
    hide ra
    "Speak of the devil and he comes, and just as Quiel finished his tirade. Your barely alive phone suddenly sprang alive!"
    play sound "audio/sfx/emergency alarm.ogg"
    show text at truecenter
    pause 2.5
    hide text
    "You could only glimpse a few words before the screen turned to black."
    "“RED RAINFALL WARNING, TYPHOON WARNING”"
    stop sound
    y "Huh, red rainfall?"
    q "Oh!"
    q "That means we should evacuate-"
    y "Wait, what? "
    q "-the color-coded rainfall system also has yellow and orange rainfalls, which means to monitor the weather condition-"
    y "Then shouldn't we be evacuating now?"
    q "-and to stay alert for possible danger and evacuation respectively."
    y "Quiel? Evacuation?"
    show quiel thinking at right
    q "Oh."
    q "I talked too much didn't I?"
    y "A bit."
    q "So what did you say right now?"
    y "Well, since the rainfall signal is red right now, shouldn't we be evacuating?"
    show quiel explain at right
    q "Well, in regards to your question.."
    q "It's probably way too late for that."
    q "The safest option right now is to hunker down here!"
    q "So what do you want to know next?"
    jump officechoice

label board:
    "You walk towards a bulletin board on wheels, a map was hung on one side of it. Colors strewn about, you do not recognize the place being illustrated."
    y "What's this supposed to be?"
    k "It looks like a hazard map."
    q "Well, you're right Karina! It is a hazard map!"
    q "Specifically, a hazard map of the Philippines by some organization called DOST."
    q "I think dad told me that it's name was NOAH and that it was about flooding and rainfall scenarios."
    y "That's interesting to know."
    q "That's not all though!"
    scene office2
    with dissolve
    "Quiel then proceeded to flip the board. Showing multiple pictures and graphs."
    "One of which is a picture of a satellite and another is some kind of scale from 1-12."
    q "That satellite is called Himawari-8, dad uses it to check the weather using infrared when he worked at someplace called PAGASA."
    q "Also coincidentally, mom’s name is Himawari, I reckon they got together because of that."
    k "And the scale?"
    q "Oh that's called a Beaufort scale, if I remember right it's used to measure wind speed."
    y "Like gales and things?"
    q "Like gales and things."
    pause 0.2
    q "So what do you want to know next?"
    jump officechoice

label imdone:
    show quiel happy at right
    show karina neutral at left 
    y "Well, my curiosity has been satisfied. I think we should go now, unless Karina wants to look round more?"
    k "No need, I am fine."
    q "Oh, okay!"
    q "I've gotta do something quick so..."
    "Quiel skips out of the office."
    hide quiel 
    with dissolve
    q "Just remember to close the door!"


    if karina_route:
     jump karinaroute
    else: 
     jump quielroute
    

 
#the juicy part na

label karinaroute:
    play music "audio/bgm/neutrally happy.ogg"
    scene living room 
    with fade
    "The majority of your time was spent chatting with Quiel, with Karina interjecting occasionally to provide additional topics or to clarify something."
    "Though, you can't help but notice that Karina was distracted, her eyes often lingered on the radio."
    "Which was broadcasting updates about the ongoing typhoon."
    y "I don't think they’re going to run the lottery."
    show karina neutral at left
    y "Especially in this weather, Karina."
    "You call her out, she looks at you and Quiel immediately becomes quiet in an effort to reduce his presence."
    y "It's probably best to wait until the typhoon passed."
    "Karina's gaze flickered and she nodded."
    k "Very well."
    show quiel nervous at right
    q "O-okay then."
    show quiel happy at right
    q "Anyways, have you heard abou-"
    show radio at truecenter with dissolve
    "Quiel tried to defuse the situation but was cut off by a surprising jingle from the radio."
    play sound "audio/sfx/radio.ogg"
    "Radio" "Welcome to Lotto-Unli 5000, the best lottery around!"
    show karina confused at left
    "Karina’s eyes lit up, ears trained on the radio."
    "The radio then spoke about the rules of the lottery, its reward of 500 million and how to avail a winning ticket."
    "Eventually the program reached its most anticipated part, the drawing of the winning numbers. All of you listening attentively."
    "Radio" "The winning numbers are 24-30-01-27-04-23!"
    #ipagalaw si karina at shake screen din
    "Karina suddenly jumped and you fell down in surprise."
    show quiel shocked at right
    q "Don't tell me you won!?"
    show karina bigsmile at left
    "You and Quiel were blinded by the radiance of her smile."
    k "Yes I have!"
    y "That's great!"
    "You were genuinely happy for her, thankfully the universe was thinking that now was the time where things looked up for her."
    "And as she was walking excitedly across the rooms, thanking all sorts of spirits and deities for the current blessings."
    play sound "audio/sfx/woosh.ogg"
    "A sudden gust wrecked through the room, snuffing the light from the candle and whisking the winning lottery ticket away."
    stop music
    show karina bigsmile frozen    
    "Karina froze."
    "It all happened too quickly. With no time to react, you all watched as the neon green ticket was swept outside."
    "She wordlessly walked towards the front door and opened it."
    scene door close
    with fade
    play sound "audio/sfx/slam.ogg"
    "Quiel slammed it shut, stopping Karina in her tracks"
    play music "audio/bgm/dark tone bgm.ogg" fadein 1.0
    show quiel concerned at right
    q "You can't possibly be thinking of going outside are you?"
    show karina neutral at left
    k "Yes I am, now move Quiel."
    "Karina glared at Quiel and he shivered, but didn’t budge."
    show quiel nervous at right
    q "N-no can do Karina, i-it's way too dangerous outside."
    k "I said move."
    "Karina stopped glaring but that dangerous feeling that gave you and Quiel goosebumps grew."
    "Quiel looks at you for help."
    show quiel concerned at right
    q "Tell Karina that it's too dangerous outside! She could die!"
    y "Q-Quiel’s right Karina! If you go out now when the typhoon is at its peak..."
    y "You would die!"
    "Karina looked at you, almost disappointed."
    "Thankfully that dangerous glint in her eye lightened, barely." 
    "Quiel took his chance to fully defuse the situation."
    q "It's just a lottery ticket Karina!"
    q "There’s no need to throw your life away for 500 million."
    "He should not have said that."
    "All the stress and frustration from her current situation of caring for an ill mother and working to pay the bills and medicine while also being one of the best students suddenly burst forth."
    show karina angry at left
    k "Just 500 million?!"
    k "JUST 500 MILLION?!"
    k "YOU DO NOT UNDERSTAND HOW MUCH THAT 500 MILLION MEANS TO ME!"
    k "MY MOTHER IS ILL! I AM THE ONLY ONE ABLE TO TAKE CARE OF HER, I AM THE ONE WHO EARNS THE MONEY TO PAY THE BILLS WHILE ALSO BEING A TOP SCORER TO GET A SCHOLARSHIP JUST TO SURVIVE! SO YOU!"
    "Karina points at Quiel."
    show quiel nervous at right
    k "A RICH KID CANNOT POSSIBLY UNDERSTAND! BECAUSE ALL YOU HAVE TO DO IS ASK MOMMY AND DADDY FOR IT AND YOU CAN GET IT!"
    y "Karina sto-"
    k "NO! SHUT UP!"
    k "YOU DO NOT KNOW HOW MUCH I HAVE LOST JUST TO CONTINUE SURVIVING!"
    k "THE ONLY REASON WHY I PERSEVERED IS TO MAKE SURE THAT MY MOTHER LIVES!" 
    k "SHE IS THE ONLY FAMILY I HAVE LEFT, SO PLEASE MOVE!"
    "Quiel just stood there, unable to comprehend the words uttered from her mouth."
    show quiel shocked at right
    q "I-"
    "She sighs, that dangerous feeling receding like the tides."
    show karina neutral at left
    k "Just move."
    k "Please."
    "And Quiel obliged, he steps aside."
    scene door open with fade
    hide karina with fade
    "She opens the door and is greeted by a torrent of wind and rain." 
    "She just walks through."
    "Before she passed through the door frame, you grabbed her arm."
    k "Are you going to stop me?"
    menu: 
        "Let go":
            jump letgo
        "Go with her":
            jump gowithher

label letgo:
    "You let go of her arm."
    play music "audio/bgm/outside.mp3"
    "She takes it back and begins walking away from the house."
    y "Just be safe alright?"
    "Her footsteps stopped for a second."
    k "I am not allowed to die, I still have things to do."
    "And with those words she walked away and into the storm."
    jump end5


label gowithher:
    y "Take me with you!"
    "Karina's eyes widened, her lips curled into a faint smile."
    k "Sure."
    play music "audio/bgm/outside.mp3"
    scene outside
    with fade
    "The search was made harder due to the endless rain and the wind blowing said rain into your eyes."
    "Thankfully, the ticket was a bright neon green which contrasted with the grays of the town."
    "Eventually you found the ticket, it was stuck on a store sign. After grabbing it, you quickly give it to Karina for safekeeping."
    k "I think you should keep it for now."
    y "Oh! Sure."
    "You were surprised but you still obliged and kept it in your pocket."
    "Whilst you were walking back through the cold typhoon-wrought town, the occasional stray debris brought little trouble to both of you."
    "Luckily no injuries were sustained and you soon found yourselves near Quiel’s house."
    scene riverbank
    "You hastened your footsteps, feeling a bit weak perhaps due to staying in the near-icy wind and rain."
    play sound "audio/sfx/woosh long.ogg" volume 0.7
    "You hear a whizz."
    stop music
    play sound "audio/sfx/yero thud.ogg"
    scene karina thud cg
    with fade
    "You look back just in time to see Karina be hit in the head with a stray piece of roofing."
    scene riverbank
    "Her body drops and rolls over."
    "Straight into the raging river."
    y "KARINAAA!!!"
    scene overlookriver
    "You rush over, trying to see where she had gone."
    "Quiel heard you scream and rushed over from inside his house."
    q "What happened?!"
    y "KARINA GOT HIT AND FELL IN THE RIVER!"
    "You were panicking now. Brain turning into overdrive, adrenaline rushing through your veins."
    "With no time to think, you jump."
    play sound "audio/sfx/water jump.ogg"
    play music "audio/bgm/swim.mp3"
    scene insideriver
    if salve_project:
        jump nobouy
    else:
        jump hasbouy

label nobouy:
    "The river was chilling, the rapids almost took you with them." 
    "But the murky water and the debris caught by the waves made it hard to see where Karina was. "
    "After a couple of minutes searching, you stopped, unable to keep on swimming since you were already feeling fatigued."
    "You only hoped that Karina would turn up alright when the typhoon passed."
    jump end2

label hasbouy:
    play sound "audio/sfx/underwater.mp3" loop
    "The river was cold and the currents almost caught you."
    "Although the murky water and the debris caught by the waves made it hard to see where Karina was, you eventually find her."
    "Grabbing her, you swim up."
    scene riverbank 
    "Breaking the surface, you swim towards the riverbank."
    "The strong waves were making it hard to carry you both to the riverbank."
    "In the midst of pulling you both to shore, you suddenly felt weak. The adrenaline has faded, and in its place is fatigue."
    "Your strength suddenly waned and you found yourself unable to pull both you and Karina above the water."
    scene insideriver
    "However a saving grace appeared, in the form of a ring with a string being thrown from the river banks."
    scene outside
    "You grab hold and pull Karina into the Lifesaver Buoy. Using the remnants of your strength, you keep holding on."
    stop sound
    show quiel concerned at right with dissolve
    "You were dragged up on the riverbank. Quiel runs over, panting from the effort made in pulling two people."
    y "Get.. Karina... Inside."
    q "Right!"
    show quiel relieved at right with dissolve
    q "Ah good, she's still alive!"
    hide quiel
    "After seeing Quiel begin moving Karina inside his house, you begin to move as well."
    play music "audio/bgm/outside.mp3"
    scene front house
    with fade
    "Your speed was slow, slow enough that Quiel had time to come back and help you."
    "It only took a few moments for you to go inside the house with the help of Quiel."
    scene living room
    "Once you got inside Quiel's house, you fought with the creeping sense of exhaustion and proceeded to check on Karina."
    show quiel concerned
    "However, you were stopped by Quiel."
    q "No you are not supposed to move, you are supposed to rest!"
    "You begrudgingly obliged and when you laid down, sleep took you."
    scene living room with fade
    "When you woke up, there was a coldness on your forehead." 
    "You looked around and saw Karina beside you, a cloth on her forehead as well."
    jump end1


      

label quielroute:
    play music "audio/bgm/neutrally happy.ogg"
    scene living room
    show quiel happy at right
    show karina neutral
    with fade
    "Only a short moment of silence was observed in the presence of Quiel, his surprisingly strong conversational skills ensured that no one was left behind in the conversation."
    "Karina suddenly stood up."
    k "I have to go to the bathroom, where can I find it?"
    q "Oh, just take a right from the office. You'll know it when you see it"
    hide karina
    with dissolve
    pause 0.2
    show quiel happy at center
    with dissolve
    "And with that Karina leaves the living room."
    play sound "audio/sfx/slam.ogg"
    "Out of nowhere you hear a door slamming, you and Quiel share a look."
    show quiel confused 
    y "I'll-"
    q "No, I'll check it."
    y "How about we both check instead?"
    show quiel happy
    q "Good idea!"
    scene patio
    with fade
    "You and Quiel eventually find the source of the noise, it was the gate from the patio."
    "It was loosened from its hinges by the seemingly endless wind and rain."
    q "Ah, there’s a bunch of tools in the lower cabinet in the kitchen. Could you get it for me?"
    y "Sure."
    scene kitchen
    with fade
    "And you went, it was surprisingly easy to find, even though it was not your house."
    play sound "audio/sfx/metal crash.mp3"  
    "But as soon as you got the tools, you hear a loud crash and Karina pops out from the living room."
    show karina confused at right
    k "What was that noise?"
    y "That came from the patio!"
    "Without any time to explain you rush through the house, heading towards the patio, fearing the worst."
    "The door was hard to open, and it was not because of the wind."
    scene quiel patio cg
    with fade
    play music "audio/bgm/dramatic piano bgm.ogg" fadein 1.0
    "As your fears have turned into reality, you find that it was because of the debris strewn about."
    "Your eyes scan the debris, immediately finding a Quiel under a section of the roof."
    "The wind and rain didn't stop your efforts in moving the planks and debris away from Quiel."
    y "Karina! Help me get Quiel out!"
    "It only took a second for Karina to arrive."
    k "Here."
    scene kitchen
    with dissolve
    "With Karina’s help, you quickly drag an unconscious Quiel inside the house, away from the raging storm outside."
    "Quiel’s limp body was cold from the rain, you quickly remember what to do in case a situation occurs."
    scene living room
    with fade
    show karina confused at right
    "While you were checking Quiel for any more wounds, Karina brought back a first aid kit."
    "You opened the first aid kit and heard Karina gasp."
    show karina lookdown at right
    k "Something is missing in the kit."
    y "Huh?"
    show first aid kit at truecenter
    k "There is no antibiotics or alcohol, only gauze and bandages."
    "Looking down, Karina was correct, which is a problem."
    "Because of the rain, the water from the tap is dirty so you couldn’t clean the wounds from there."
    "Plus the power is out so the induction cooker can't be used to sterilize the water."
    "If only you had something else to use."

    if salve_project:
        hide first aid kit
        show karina lookdown
        play music "audio/bgm/hopeful piano bgm.ogg"
        y "The salve! We could use the salve!"
        k "But it could also cause the situation to worsen."
        show karina neutral
        k "We did leave it at school for a few weeks."
        y "Isn’t this your family recipe?"
        k "It is. But that does not mean that I trust it."
        show karina lookdown
        k "There’s a reason why traditional medicine is not used anymore."
        y "But it's our only chance!"
        "You plead with Karina, staring deep into her eyes."
        show karina neutral
        "The stare lasted for a few seconds, emotions flickered in her gaze, she sighed."
        k "We can use it, but we need to watch his condition carefully. "
        k "Using the salve might cause him problems."
        y "Then I'll be the first to watch him."
        "You promise, and with no other options, you use the salve."
        with fade
        "You wipe the wounds and Karina helps in applying the salve."
        "You hope that this would work."
        jump end3
    else:
        hide first aid kit
        show karina lookdown
        "But you couldn’t think of something to help Quiel."
        jump end4

label end1:
    play music "audio/bgm/hopeful piano bgm.ogg"
    scene living room
    with fade
    "There was no surprise when you found out that both you and Karina had caught a fever."
    "After all, both of you spent a long time in the typhoon-stricken area where the wind and rain battered your bodies and you both took a long soak in the river."
    "Luckily, both of you were in safe hands."
    "Quiel worked tirelessly, keeping you both away from critical conditions and into a recovering state."
    scene living room
    with fade
    "Surprisingly, Karina recovered first."
    "She apologized to Quiel, who accepted it without issue."
    "She then decided to be the one to nurse you."
    "Quiel disagreed but a look from Karina shut him down."
    "While you were being nursed, you gave her the ticket."
    "Upon seeing you give her the ticket, she smiled and thanked you."
    "Karina’s subsequent actions were filled with gentleness, you are unsure if this is just her way of thanking you or if it meant something else."
    $ goodend = True
    jump endall

label end2:
    scene riverbank 
    with fade
    "You pulled yourself up into dry land, Quiel quickly rushing over to check on you."
    scene living room with dissolve
    "He ushered you into his house, you didn't stop him, or rather you couldn’t."
    "Waking up, you were determined to find Karina."
    "Quiel didn't stop you then, because he was in the bathroom."
    "Sneaking out, the wind and rain greeted you once again."
    "The search begins."
    scene riverbank
    with fade
    "You first searched towards the river banks, perhaps Karina washed up there."
    "No dice."
    "Karina was not in the river banks."
    "You kept searching."
    "Eventually, you found yourself just staring towards the rapids, seemingly unaffected by the storm."
    "Then your eyes were drawn towards a figure in the river, caught on a branch."
    play music "audio/bgm/lamenting piano bgm.ogg" fadein 1.0
    scene karinadrowned
    with dissolve
    "You immediately rush towards it, bringing it to shore."
    scene riverbank
    with dissolve
    "It's Karina, but she is not breathing anymore."
    scene outside
    with fade
    "You don't know how long you stared at her body until you were found by Quiel."
    "You feel that it was all your fault."
    "If only you had tried harder or tried another way then maybe she would be alive today."
    $ goodend = False
    jump endall

label end3:
    play music "audio/bgm/hopeful piano bgm.ogg"
    scene living room
    with fade
    "Next few hours were filled with tension."
    "You checked on Quiel’s condition every few minutes, checking his temperature and reapplying the salve."
    "Eventually, his eyes opened, signaling his awakening."
    show quiel confused with dissolve 
    "He immediately tried sitting up, which you stopped."
    "He asked you what happened, and you explained to him the recent events."
    "While you were retelling the story of how you and Karina saved him from a likely death, he shush-ed you."
    show quiel thinking
    "He said that he heard enough, which brought a stop to your storytelling."
    "After a second of silence, he thanked you both and fell asleep immediately after."
    hide quiel with dissolve
    "You and Karina shared a look, before you both continued on monitoring his condition."
    scene living room 
    with fade
    "Eventually, he got better and was soon well enough to do things without you and Karina helping him."
    "It only took him a moment before resuming his sunny demeanor, bringing back life to the suddenly dreary house."
    "You also notice him giving you more attention than usual in conversations."
    "Possibly as a thank you for saving his life but his actions meant that it was not just a thank you for him."
    $ goodend = True
    jump endall

label end4:
    play music "audio/bgm/dramatic piano bgm.ogg" fadein 1.0
    scene living room
    with fade
    "The following hours were nerve wracking."
    "With you and Karina taking turns to watch over Quiel, unable to alleviate his worsening condition."
    "In the end, at the dawn of the next day."
    "Quiel breathed his last."
    "You could only watch as his breaths quickened then slowed, then stopped."
    "Like the sun setting."
    "You felt cold as you cried into Karina’s shoulder."
    "While sobbing, you wondered if you could’ve done something different." 
    "Then maybe Quiel would’ve lived."
    $ goodend = False
    jump endall

label end5:
    scene living room
    with fade
    "An hour later, you wanted to find Karina."
    "Quiel didn't stop you then, instead he wanted to help too."
    "Once both of you prepared to go out of into the storm, you set out."
    "The search begins."
    scene outside
    with fade
    "Both of you first searched towards the town center, perhaps Karina was seeking shelter there."
    "No dice."
    "Karina was nowhere to be found. Only a few other townsfolk were there."
    "They wanted you to stay with them where it was safe but you didn't want to stop the search."
    scene riverbank
    with fade
    "Eventually, you found yourself near the riverbank." 
    "You've lost hope by then."
    "You just stared at the rapids, seemingly unaffected by the storm."
    "Then your eyes were drawn towards a figure in the river, caught on a branch."
    play music "audio/bgm/lamenting piano bgm.ogg" fadein 1.0
    scene karinadrowned
    with dissolve
    "Quiel immediately rushed towards it, bringing it to shore."
    scene riverbank
    with dissolve
    "It's Karina, but she is not breathing anymore."
    "In her hands, she tightly clutches a green ticket."
    scene outside
    with fade
    "You don't know how long you cried into Quiel's shoulder."
    "It was all your fault."
    "If only you had tried harder to stop her or tried another way then maybe she would be alive today."
    $ goodend = False
    jump endall

label endall:
    play music "audio/bgm/ending.mp3"
    scene endall
    with fade
    "The day after the typhoon struck, the survivors looked around and the damage was laid bare for all to see."
    "Everyone in the town lost something because of this, some lost money, while others lost friends or family."
    "With the town caught by surprise, the devastation done by the typhoon was immense."
    "Thankfully all hope was not lost." 
    "When the other towns and cities heard of your town’s plight, they sent their aid. "
    "Charities from all over the globe arrived in droves, and assisted in the restoration of your town."
    "You watched this all happen."
    "You, who was caught right in the center of the disaster."
    scene black
    pause 1.0
    if goodend:
        "Good Ending Achieved"
    else:
        "Bad Ending Achieved"
    
    return
