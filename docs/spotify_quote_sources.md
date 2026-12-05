# Spotify Quote Collection

The collection in `src/plugins/spotify_now_playing/quotes.py` contains 100
unique entries, each 1-15 whitespace-separated words, from the 26 requested
names. It contains no InkyPi-authored entries. Counts are intentionally uneven:
selection and source quality take priority over equal representation.

## Attribution Rules

- Each entry records a work, speech, interview, or quotation reference in `source`.
- An excerpt is a contiguous passage, not a rewritten summary. Leading capitals
  and closing punctuation may be normalized for a standalone card.
- Translations are English renderings, not the speaker's original English words.
  Sun Tzu uses Lionel Giles; Aristotle uses W. D. Ross; Leonardo uses the
  Jean Paul Richter notebook edition. Other translated entries are labeled.
- Sensei Wu is a fictional Ninjago character. His entries credit dialogue, not a
  historical philosopher. Fan transcripts are secondary references, not official
  scripts. Shakespeare and Rowling entries also identify characters when needed.
- A credited speaker or writer need not have invented a saying. Buffett explicitly
  quotes Benjamin Graham in one entry; Jobs quotes the Whole Earth Catalog.
  Franklin's almanac and Wu's dialogue also use pre-existing proverbial sayings.
- Recollections reported after a person's lifetime are labeled as such. Newton's
  reported recollection is not presented as a surviving interview transcript.
- Avoid unsourced quote-image sites, invented paraphrases, and disputed attributions.
  In particular, do not restore the fish/tree line as Einstein, the habits/excellence
  maxim as Aristotle, or the simplicity/sophistication slogan as Leonardo.

## Reading References

These links support reviewing the bibliographic labels in the data. Where the
link is a secondary quotation index, follow its work/page references rather than
treating the index alone as independent authentication. Historical spelling,
punctuation, and translation can differ between editions.

| Credit | Entries | References |
| --- | ---: | --- |
| Sensei Wu | 3 | [Rise of the Snakes dialogue](https://en.wikiquote.org/wiki/Ninjago_(TV_series)#Rise_of_the_Snakes); fictional character, secondary transcript |
| Sun Tzu | 6 | [The Art of War, Giles translation](https://www.gutenberg.org/files/132/132-h/132-h.htm), chapters III, VI, VII and XI |
| Aristotle | 4 | [Nicomachean Ethics, Book II](https://classics.mit.edu/Aristotle/nicomachaen.2.ii.html), sections 1, 3 and 6 |
| William Shakespeare | 10 | [Folger's Shakespeare texts](https://www.folger.edu/explore/shakespeares-works/); play, act, scene and character recorded per entry |
| Martin Luther King Jr. | 4 | [Oberlin speech archive](https://www.oberlin.edu/archives/exhibits/king); In a Word (1968); I've Been to the Mountaintop (1968); Letter from Birmingham Jail (1963) |
| Barack Obama | 4 | [2008 primary speech transcript](https://www.theguardian.com/commentisfree/2008/jan/27/yeswecan); [2011 CBC address](https://obamawhitehouse.archives.gov/the-press-office/2011/09/24/remarks-president-congressional-Black-caucus-foundation-annual-phoenix-a/); New Hampshire and Super Tuesday (2008), and election victory (2012) speeches |
| Michelle Obama | 3 | Democratic National Convention (2016); [final First Lady remarks transcript](https://time.com/4626283/michelle-obama-final-remarks-transcript/) (2017) |
| Leonardo da Vinci | 5 | [Richter notebook edition and source references](https://en.wikiquote.org/wiki/Leonardo_da_Vinci#The_Notebooks_of_Leonardo_da_Vinci_(1883)); [notebook XIX transcription](https://en.wikisource.org/wiki/The_Notebooks_of_Leonardo_Da_Vinci/XIX) |
| Walt Disney | 3 | [D23 quotation archive](https://d23.com/walt-disney-quote/page/6/); 1965 annual report, excerpts |
| J.K. Rowling | 3 | [Harvard commencement transcript](https://news.harvard.edu/gazette/story/2008/06/text-of-j-k-rowling-speech/); [official Philosopher's Stone dialogue reference](https://www.harrypotter.com/features/important-pieces-of-dialogue-from-philosophers-stone) |
| Arnold Schwarzenegger | 5 | [USC's contemporary speech account](https://usctrojans.com/sports/2017/6/16/blog-2009-05-hearing-from-the-governator-html), 2009 |
| Bill Gates | 3 | The Road Ahead (1995); [his NAU speech, republished with Gatesnotes](https://www.weforum.org/stories/education-and-skills/bill-gates-advices-graduating-students), 2023 |
| Elon Musk | 3 | [Interview quotation references](https://en.wikiquote.org/wiki/Elon_Musk); [The Henry Ford interview transcript](https://www.thehenryford.org/documents/default-source/default-document-library/transcript_musk_full-length.pdf); CBS 60 Minutes interview, 2012 |
| Warren Buffett | 3 | [1988 letter](https://www.berkshirehathaway.com/letters/1988.html); [1989 letter](https://www.berkshirehathaway.com/letters/1989.html); [2008 letter, quoting Graham](https://www.berkshirehathaway.com/letters/2008ltr.pdf) |
| Benjamin Franklin | 6 | [Poor Richard quotation references](https://en.wikiquote.org/wiki/Benjamin_Franklin#Poor_Richard's_Almanack_(1733-1758)); [The Way to Wealth](https://www.gutenberg.org/cache/epub/43855/pg43855-images.html) |
| Abraham Lincoln | 4 | [Sourced quotation index](https://en.wikiquote.org/wiki/Abraham_Lincoln); Notes for a Law Lecture (1850), letter to Fanny McCullough (1862), internal improvements speech (1848), Cooper Union address (1860) |
| Anne Frank | 3 | [Diary and Give! translation references](https://en.wikiquote.org/wiki/Anne_Frank); dates and work recorded per entry |
| Stephen Hawking | 3 | [Estate biography](https://www.hawking.org.uk/biography); [2006 remarks reference](https://en.wikiquote.org/wiki/Stephen_Hawking) |
| Dr. Seuss | 3 | [Book quotation references](https://en.wikiquote.org/wiki/Dr._Seuss); Horton Hears a Who! and Oh, the Places You'll Go!; fictional/narrator text |
| Steve Jobs | 4 | [Stanford commencement transcript](https://news.stanford.edu/stories/2005/06/youve-got-find-love-jobs-says), 2005; final entry quotes the Whole Earth Catalog |
| Magnus Carlsen | 2 | [2014 AMA excerpts and link to original answers](https://www.chess.com/news/view/carlsen-on-reddit-6919) |
| Albert Einstein | 4 | [Interview and letter references](https://en.wikiquote.org/wiki/Albert_Einstein); Viereck interview (1929), Miller interview (1955), letter to Eduard (1930) |
| Isaac Newton | 3 | [Letter, manuscript and recollection references](https://en.wikiquote.org/wiki/Isaac_Newton); the Hooke letter uses modernized spelling |
| Charles Darwin | 3 | [Autobiography](https://www.gutenberg.org/files/2010/2010-h/2010-h.htm), excerpts from the closing assessment of his work |
| Nikola Tesla | 3 | [Published article references](https://en.wikiquote.org/wiki/Nikola_Tesla); An Inventor's Seasoned Ideas and Radio Power Will Revolutionize the World (1934) |
| Garry Kasparov | 3 | [How Life Imitates Chess chapter references](https://en.wikiquote.org/wiki/Garry_Kasparov#How_Life_Imitates_Chess_(2007)); [The Talks interview on his own site](https://www.kasparov.com/the-talks-interview-march-11-2020/) |

## Deployment

The collection is bundled with the plugin; neither the Pi nor the Mac downloads
quotes at runtime. Deploy the updated code to the Pi and restart InkyPi. The next
quote render will use the new text. Changing this file on the Mac or GitHub alone
does not update the running Pi.

The existing shuffled deck stores numeric positions. With 100 entries before and
after this replacement, its remaining positions stay valid and refer to the new
collection. A deck reset or a state-cache deletion is not required.
