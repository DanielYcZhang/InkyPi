from typing import NamedTuple


class MotivationalQuote(NamedTuple):
    text: str
    author: str
    source: str


# Source notes and attribution caveats: docs/spotify_quote_sources.md.
MOTIVATIONAL_QUOTES = (
    # Sensei Wu
    MotivationalQuote("Never put off until tomorrow what can be done today.", "Sensei Wu", "Ninjago: Rise of the Snakes; fictional dialogue"),
    MotivationalQuote("Even lessons learned the hard way are lessons learned.", "Sensei Wu", "Ninjago: Rise of the Snakes; fictional dialogue excerpt"),
    MotivationalQuote("Your time will come.", "Sensei Wu", "Ninjago: Rise of the Snakes; fictional dialogue excerpt"),

    # Sun Tzu
    MotivationalQuote("He will win who knows when to fight and when not to fight.", "Sun Tzu", "The Art of War, III.17; Lionel Giles translation"),
    MotivationalQuote("Ponder and deliberate before you make a move.", "Sun Tzu", "The Art of War, VII.21; Lionel Giles translation"),
    MotivationalQuote("Concentrate your energy and hoard your strength.", "Sun Tzu", "The Art of War, XI.22; Lionel Giles translation"),
    MotivationalQuote("He will win who, prepared himself, waits to take the enemy unprepared.", "Sun Tzu", "The Art of War, III.17; Lionel Giles translation"),
    MotivationalQuote("Do not repeat the tactics which have gained you one victory.", "Sun Tzu", "The Art of War, VI.28; Lionel Giles translation, excerpt"),
    MotivationalQuote("The clever combatant imposes his will on the enemy.", "Sun Tzu", "The Art of War, VI.2; Lionel Giles translation, excerpt"),

    # Aristotle
    MotivationalQuote("We become just by doing just acts.", "Aristotle", "Nicomachean Ethics, II.1; W. D. Ross translation, excerpt"),
    MotivationalQuote("States of character arise out of like activities.", "Aristotle", "Nicomachean Ethics, II.1; W. D. Ross translation, excerpt"),
    MotivationalQuote("For even the good is better when it is harder.", "Aristotle", "Nicomachean Ethics, II.3; W. D. Ross translation, excerpt"),
    MotivationalQuote("Virtue, then, is a state of character concerned with choice.", "Aristotle", "Nicomachean Ethics, II.6; W. D. Ross translation, excerpt"),

    # William Shakespeare
    MotivationalQuote("This above all: to thine own self be true.", "William Shakespeare", "Hamlet, I.3; Polonius"),
    MotivationalQuote("Our doubts are traitors, and make us lose the good we oft might win.", "William Shakespeare", "Measure for Measure, I.4; Lucio, excerpt"),
    MotivationalQuote("The fault, dear Brutus, is not in our stars, but in ourselves.", "William Shakespeare", "Julius Caesar, I.2; Cassius, excerpt"),
    MotivationalQuote("What's past is prologue.", "William Shakespeare", "The Tempest, II.1; Antonio, excerpt"),
    MotivationalQuote("Sweet are the uses of adversity.", "William Shakespeare", "As You Like It, II.1; Duke Senior, excerpt"),
    MotivationalQuote("Our remedies oft in ourselves do lie.", "William Shakespeare", "All's Well That Ends Well, I.1; Helen, excerpt"),
    MotivationalQuote("Be not afraid of greatness.", "William Shakespeare", "Twelfth Night, II.5; letter read by Malvolio, excerpt"),
    MotivationalQuote("All things are ready, if our minds be so.", "William Shakespeare", "Henry V, IV.3; King Henry"),
    MotivationalQuote("Wisely and slow. They stumble that run fast.", "William Shakespeare", "Romeo and Juliet, II.3; Friar Lawrence"),
    MotivationalQuote("There is nothing either good or bad but thinking makes it so.", "William Shakespeare", "Hamlet, II.2; Hamlet, excerpt"),

    # Martin Luther King Jr.
    MotivationalQuote("The time is always right to do right.", "Martin Luther King Jr.", "Oberlin College commencement address, 1965; excerpt"),
    MotivationalQuote("We must accept finite disappointment, but never lose infinite hope.", "Martin Luther King Jr.", "In a Word, 1968"),
    MotivationalQuote("Only when it is dark enough can you see the stars.", "Martin Luther King Jr.", "I've Been to the Mountaintop, 1968; excerpt"),
    MotivationalQuote("We must use time creatively.", "Martin Luther King Jr.", "Letter from Birmingham Jail, 1963; excerpt"),

    # Barack Obama
    MotivationalQuote("We are the change that we seek.", "Barack Obama", "Super Tuesday speech, 2008"),
    MotivationalQuote("Yes we can.", "Barack Obama", "New Hampshire primary speech, 2008; excerpt"),
    MotivationalQuote("The best is yet to come.", "Barack Obama", "Election victory speech, 2012; excerpt"),
    MotivationalQuote("The future rewards those who press on.", "Barack Obama", "Congressional Black Caucus Foundation address, 2011; excerpt"),

    # Michelle Obama
    MotivationalQuote("When they go low, we go high.", "Michelle Obama", "Democratic National Convention speech, 2016; excerpt"),
    MotivationalQuote("Be focused. Be determined. Be hopeful. Be empowered.", "Michelle Obama", "School Counselor of the Year remarks, 2017; excerpt"),
    MotivationalQuote("Lead by example with hope, never fear.", "Michelle Obama", "School Counselor of the Year remarks, 2017"),

    # Leonardo da Vinci
    MotivationalQuote("Obstacles cannot crush me.", "Leonardo da Vinci", "The Notebooks of Leonardo da Vinci, 1883; Jean Paul Richter translation"),
    MotivationalQuote("Every obstacle yields to stern resolve.", "Leonardo da Vinci", "The Notebooks of Leonardo da Vinci, 1883; Jean Paul Richter translation"),
    MotivationalQuote("Wisdom is the daughter of experience.", "Leonardo da Vinci", "The Notebooks of Leonardo da Vinci, 1883; Jean Paul Richter translation"),
    MotivationalQuote("All our knowledge has its origin in our perceptions.", "Leonardo da Vinci", "The Notebooks of Leonardo da Vinci, 1883; Jean Paul Richter translation"),
    MotivationalQuote("Life well spent is long.", "Leonardo da Vinci", "The Notebooks of Leonardo da Vinci, 1883; Jean Paul Richter translation"),

    # Walt Disney
    MotivationalQuote("It's kind of fun to do the impossible.", "Walt Disney", "Disney's D23 quotation archive"),
    MotivationalQuote("We keep moving forward.", "Walt Disney", "1965 annual report; excerpt"),
    MotivationalQuote("Curiosity keeps leading us down new paths.", "Walt Disney", "1965 annual report; excerpt"),

    # J.K. Rowling
    MotivationalQuote("We do not need magic to change the world.", "J.K. Rowling", "Harvard commencement address, 2008; excerpt"),
    MotivationalQuote("Rock bottom became the solid foundation on which I rebuilt my life.", "J.K. Rowling", "Harvard commencement address, 2008; excerpt"),
    MotivationalQuote("It does not do to dwell on dreams and forget to live.", "J.K. Rowling", "Harry Potter and the Philosopher's Stone, chapter 12; Dumbledore, excerpt"),

    # Arnold Schwarzenegger
    MotivationalQuote("Trust yourself.", "Arnold Schwarzenegger", "USC commencement address, 2009; excerpt"),
    MotivationalQuote("Don't be afraid to fail.", "Arnold Schwarzenegger", "USC commencement address, 2009; excerpt"),
    MotivationalQuote("Don't listen to the naysayers.", "Arnold Schwarzenegger", "USC commencement address, 2009; excerpt"),
    MotivationalQuote("Work your butt off.", "Arnold Schwarzenegger", "USC commencement address, 2009; excerpt"),
    MotivationalQuote("Give something back.", "Arnold Schwarzenegger", "USC commencement address, 2009; excerpt"),

    # Bill Gates
    MotivationalQuote("Success is a lousy teacher.", "Bill Gates", "The Road Ahead, 1995; excerpt"),
    MotivationalQuote("Your life isn't a one-act play.", "Bill Gates", "Northern Arizona University commencement address, 2023; excerpt"),
    MotivationalQuote("Don't underestimate the power of friendship.", "Bill Gates", "Northern Arizona University commencement address, 2023; excerpt"),

    # Elon Musk
    MotivationalQuote("I could either watch it happen, or be part of it.", "Elon Musk", "Interview quoted in Zipping Forward: Musk Starts His First Company, 2007"),
    MotivationalQuote("I think it is possible for ordinary people to choose to be extraordinary.", "Elon Musk", "The Henry Ford: On Innovation interview, 2009"),
    MotivationalQuote("I don't ever give up.", "Elon Musk", "60 Minutes interview, 2012; excerpt"),

    # Warren Buffett
    MotivationalQuote("Price is what you pay; value is what you get.", "Warren Buffett", "2008 Berkshire Hathaway shareholder letter; quoting Benjamin Graham"),
    MotivationalQuote("Our favorite holding period is forever.", "Warren Buffett", "1988 Berkshire Hathaway shareholder letter; excerpt"),
    MotivationalQuote("We enjoy the process far more than the proceeds.", "Warren Buffett", "1989 Berkshire Hathaway shareholder letter; excerpt"),

    # Benjamin Franklin
    MotivationalQuote("Well done is better than well said.", "Benjamin Franklin", "Poor Richard's Almanack, 1737"),
    MotivationalQuote("Little strokes fell great oaks.", "Benjamin Franklin", "The Way to Wealth, 1758; excerpt"),
    MotivationalQuote("Lost time is never found again.", "Benjamin Franklin", "The Way to Wealth, 1758; excerpt"),
    MotivationalQuote("There are no gains without pains.", "Benjamin Franklin", "The Way to Wealth, 1758; excerpt"),
    MotivationalQuote("Constant dropping wears away stones.", "Benjamin Franklin", "The Way to Wealth, 1758; excerpt"),
    MotivationalQuote("Diligence is the mother of good luck.", "Benjamin Franklin", "The Way to Wealth, 1758; excerpt"),

    # Abraham Lincoln
    MotivationalQuote("Leave nothing for to-morrow which can be done to-day.", "Abraham Lincoln", "Notes for a Law Lecture, 1850"),
    MotivationalQuote("You are sure to be happy again.", "Abraham Lincoln", "Letter to Fanny McCullough, 1862"),
    MotivationalQuote("Determine that the thing can and shall be done.", "Abraham Lincoln", "Speech on internal improvements, 1848; excerpt"),
    MotivationalQuote("Let us have faith that right makes might.", "Abraham Lincoln", "Cooper Union address, 1860; excerpt"),

    # Anne Frank
    MotivationalQuote("Where there's hope, there's life.", "Anne Frank", "The Diary of a Young Girl, 6 June 1944; English translation, excerpt"),
    MotivationalQuote("No one has ever become poor by giving.", "Anne Frank", "Tales from the Secret Annex: Give!, 26 March 1944; English translation, excerpt"),
    MotivationalQuote("Whoever is happy will make others happy too.", "Anne Frank", "The Diary of a Young Girl, 7 March 1944; English translation, excerpt"),

    # Stephen Hawking
    MotivationalQuote("While there's life, there is hope.", "Stephen Hawking", "Hong Kong University of Science and Technology remarks, 2006"),
    MotivationalQuote("Be curious.", "Stephen Hawking", "Stephen Hawking Estate biography; excerpt"),
    MotivationalQuote("Remember to look up at the stars and not down at your feet.", "Stephen Hawking", "Stephen Hawking Estate biography; excerpt"),

    # Dr. Seuss
    MotivationalQuote("A person's a person, no matter how small.", "Dr. Seuss", "Horton Hears a Who!, 1954"),
    MotivationalQuote("You can steer yourself any direction you choose.", "Dr. Seuss", "Oh, the Places You'll Go!, 1990; excerpt"),
    MotivationalQuote("You're off to Great Places! Today is your day!", "Dr. Seuss", "Oh, the Places You'll Go!, 1990; excerpt"),

    # Steve Jobs
    MotivationalQuote("You've got to find what you love.", "Steve Jobs", "Stanford commencement address, 2005; excerpt"),
    MotivationalQuote("Keep looking. Don't settle.", "Steve Jobs", "Stanford commencement address, 2005; excerpt"),
    MotivationalQuote("Have the courage to follow your heart and intuition.", "Steve Jobs", "Stanford commencement address, 2005; excerpt"),
    MotivationalQuote("Stay hungry. Stay foolish.", "Steve Jobs", "Stanford commencement address, 2005; quoting the Whole Earth Catalog"),

    # Magnus Carlsen
    MotivationalQuote("I always kept a very positive mindset.", "Magnus Carlsen", "Reddit Ask Me Anything, 2014; excerpt"),
    MotivationalQuote("I still feel that I have plenty to learn.", "Magnus Carlsen", "Reddit Ask Me Anything, 2014; excerpt"),

    # Albert Einstein
    MotivationalQuote("Imagination is more important than knowledge.", "Albert Einstein", "Interview with George Sylvester Viereck, 1929; excerpt"),
    MotivationalQuote("The important thing is not to stop questioning.", "Albert Einstein", "Interview with William Miller, LIFE, 1955; excerpt"),
    MotivationalQuote("Never lose a holy curiosity.", "Albert Einstein", "Interview with William Miller, LIFE, 1955"),
    MotivationalQuote("Life is like riding a bicycle. To keep your balance you must keep moving.", "Albert Einstein", "Letter to Eduard Einstein, 1930; English translation"),

    # Isaac Newton
    MotivationalQuote("If I have seen further it is by standing on the shoulders of giants.", "Isaac Newton", "Letter to Robert Hooke, 1676; modernized spelling"),
    MotivationalQuote("Truth is ever to be found in simplicity.", "Isaac Newton", "Rules for Methodizing the Apocalypse, rule 9; excerpt"),
    MotivationalQuote("I keep the subject constantly before me.", "Isaac Newton", "Recollection in Biographia Britannica, 1760; excerpt"),

    # Charles Darwin
    MotivationalQuote("I have worked as hard and as well as I could.", "Charles Darwin", "Autobiography, 1887; excerpt"),
    MotivationalQuote("I am not apt to follow blindly the lead of other men.", "Charles Darwin", "Autobiography, 1887; excerpt"),
    MotivationalQuote("My love of natural science has been steady and ardent.", "Charles Darwin", "Autobiography, 1887; excerpt"),

    # Nikola Tesla
    MotivationalQuote("No big laboratory is needed in which to think.", "Nikola Tesla", "An Inventor's Seasoned Ideas, The New York Times, 1934"),
    MotivationalQuote("Be alone, that is the secret of invention.", "Nikola Tesla", "An Inventor's Seasoned Ideas, The New York Times, 1934; excerpt"),
    MotivationalQuote("The scientific man does not aim at an immediate result.", "Nikola Tesla", "Radio Power Will Revolutionize the World, 1934"),

    # Garry Kasparov
    MotivationalQuote("It's not enough to be talented.", "Garry Kasparov", "How Life Imitates Chess, chapter 1, 2007; excerpt"),
    MotivationalQuote("Question the status quo at all times, especially when things are going well.", "Garry Kasparov", "How Life Imitates Chess, chapter 11, 2007"),
    MotivationalQuote("Success is the greatest enemy of future success.", "Garry Kasparov", "The Talks interview, 2020; excerpt"),
)
