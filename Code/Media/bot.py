from twitchio.ext import commands
import wikipedia
import os
import random
from discord_webhook import DiscordWebhook, DiscordEmbed

start = "D:/"

# keyboard.tap_key('5')

oldDir = start + "old"
newDir = start + "new"
introDir = start + "intro"
curDir = start + "current"
metaDir = start + "meta"
epDir = start
upcomingDir = start + "upcoming"

with open(epDir + '/PermitList.txt') as file:
    permitlist = [line.rstrip() for line in file]

class Bot(commands.Bot):

    def __init__(self):
        # Initialise our Bot with our access token, prefix and a list of channels to join on boot...
        # prefix can be a callable, which returns a list of strings or a string...
        # initial_channels can also be a callable which returns a list of strings...
        super().__init__(token='here', prefix='!', initial_channels=['nope'])

    async def event_ready(self):
        # Notify us when everything is ready!
        # We are logged in and ready to chat and use commands...
        print(f'Logged in as | {self.nick}')
        print(f'User id is | {self.user_id}')

    @commands.command()
    async def hello(self, ctx: commands.Context):
        # Here we have a command hello, we can invoke our command with our prefix and command name
        # e.g ?hello
        # We can also give our commands aliases (different names) to invoke with.

        # Send a hello back!
        # Sending a reply back to the channel is easy... Below is an example.
        await ctx.send(f'Hello {ctx.author.name}!')

    @commands.command()
    async def food1(self, ctx: commands.Context):
        #food 1 lookup
        with open(start + "current.txt") as file:
            epis = [line.rstrip('\n') for line in file]
            epi = epis[0]

        with open(metaDir + '/META_' + epi + '.txt') as file:
                Metafile = [line.rstrip() for line in file]

        f1 = Metafile[3]
        await ctx.send(f'The food in this episode is {f1}!')

        summary = wikipedia.summary(f1, sentences = 2, auto_suggest=False)
        await ctx.send(f'{summary[:490]}')

    @commands.command()
    async def food2(self, ctx: commands.Context):
        #food 2 lookup
        with open(start + "current.txt") as file:
            epis = [line.rstrip('\n') for line in file]
            epi = epis[0]

        with open(metaDir + '/META_' + epi + '.txt') as file:
                Metafile = [line.rstrip() for line in file]

        f2 = Metafile[4]
        await ctx.send(f'The replacement food this episode is {f2}!')

        summary = wikipedia.summary(f2, sentences = 2, auto_suggest=False)
        await ctx.send(f'{summary[:490]}')

    @commands.command()
    async def god(self, ctx: commands.Context):
        #food 2 lookup
        with open(start + "current.txt") as file:
            epis = [line.rstrip('\n') for line in file]
            epi = epis[0]

        with open(metaDir + '/META_' + epi + '.txt') as file:
                Metafile = [line.rstrip() for line in file]

        god = Metafile[5]
        await ctx.send(f'The deity mentioned in this episode is {god}!')

        summary = wikipedia.summary(god, sentences = 2, auto_suggest=False)

        if god in summary:
             await ctx.send(f'{summary[:490]}')
        else:
             await ctx.send(f"Wikipedia is bad. Couldn't find a result for {god}")
    
    @commands.command()
    async def excuse(self, ctx: commands.Context):
        #excuse lookup
        with open(start + "current.txt") as file:
            epis = [line.rstrip('\n') for line in file]
            epi = epis[0]

        with open(metaDir + '/META_' + epi + '.txt') as file:
                Metafile = [line.rstrip() for line in file]

        excuse = Metafile[6]
        await ctx.send(f"Skinner's excuse for the fire this episode is {excuse}!")

        summary = wikipedia.summary(excuse, sentences = 2, auto_suggest=False)

        if excuse in summary:
             await ctx.send(f'{summary[:490]}')
        else:
             await ctx.send(f"Wikipedia is bad. Couldn't find a result for {excuse}")
             

    @commands.command()
    async def update(self, ctx: commands.Context, cleanepi, cat, value):
        #update permitlist list
        with open(epDir + '/PermitList.txt') as file:
            permitlist = [line.rstrip() for line in file]

        #check if user is on permitlist
        if ctx.author.name in permitlist:
            with open(metaDir + '/META_' + cleanepi + '.txt') as file:
                Metafile = [line.rstrip() for line in file]

            #Extend list to 9 items
            while len(Metafile) < 9:
                Metafile.append('Unknown')

            #Set value to correct index            
            if cat.lower() == 'food1':
                Metafile[3] = value
                await ctx.send(f'Set {cat} value to {value} in {cleanepi} script metatags.')
            elif cat.lower() == 'food2':
                Metafile[4] = value
                await ctx.send(f'Set {cat} value to {value} in {cleanepi} script metatags.')
            elif cat.lower() == 'god':
                Metafile[5] = value
                await ctx.send(f'Set {cat} value to {value} in {cleanepi} script metatags.')
            elif cat.lower() == 'excuse':
                Metafile[6] = value
                await ctx.send(f'Set {cat} value to {value} in {cleanepi} script metatags.')
            elif cat.lower() == 'vase':
                Metafile[7] = value
                await ctx.send(f'Set {cat} value to {value} in {cleanepi} script metatags.')
            elif cat.lower() == 'type1':
                Metafile[8] = value
                await ctx.send(f'Set {cat} value to {value} in {cleanepi} script metatags.')
            elif cat.lower() == 'type2':
                Metafile[9] = value
                await ctx.send(f'Set {cat} value to {value} in {cleanepi} script metatags.')
            else:
                await ctx.send(f'incorrect format.')

            #write to file
            with open(metaDir + '/META_' + cleanepi + '.txt', 'w') as file:
                for line in Metafile:
                            file.write(f"{line}\n")
        else:
            await ctx.send(f'Sorry {ctx.author.name} is not in permit list.')
        
    @commands.command()
    async def newepisode(self, ctx: commands.Context):
        #update permitlist list
        with open(epDir + '/PermitList.txt') as file:
            permitlist = [line.rstrip() for line in file]

        #check if user is on permitlist
        if ctx.author.name in permitlist:
            try:
                Paths = os.listdir(upcomingDir)
                next = (min(Paths))
                os.rename(upcomingDir + '/' + next, newDir + '/' + next)

                upcoming = next.split('.',)[0]
                await ctx.send(f'The new episode, {upcoming}, has been placed next in the play queue by {ctx.author.name}.')
                webhook = DiscordWebhook(url="")

                # create embed object for webhook
                # you can set the color as a decimal (color=242424) or hex (color="03b2f8") number
                embed = DiscordEmbed(title="New Episode!!", description="[A new episode was just triggered! Click here to watch](<https://www.twitch.tv/memedhamsai>) !", color="FFFF00")

                # add embed object to webhook
                webhook.add_embed(embed)

                response = webhook.execute()
            except:
                 await ctx.send(f'Sorry, {ctx.author.name}, no new episodes in the upcoming directory.')
        else:
            await ctx.send(f'Sorry {ctx.author.name} is not in permit list.')

    @commands.command()
    async def epiroll(self, ctx: commands.Context, value):
        #update permitlist list
        with open(epDir + '/PermitList.txt') as file:
            permitlist = [line.rstrip() for line in file]

        #check if user is on permitlist
        if ctx.author.name in permitlist:
            try:
                value = int(value)
                result = random.randint(1, value)
                await ctx.send(f'Rolling... {result} was rolled by {ctx.author.name}!')
                current = 0
                while current != result:
                    Paths = os.listdir(upcomingDir)
                    next = (min(Paths))
                    os.rename(upcomingDir + '/' + next, newDir + '/' + next)

                    upcoming = next.split('.',)[0]

                    await ctx.send(f'!newepisode number {current+1} out of {result}!')
                    current = current+1 
                current = 0
                webhook = DiscordWebhook(url="")

                # create embed object for webhook
                # you can set the color as a decimal (color=242424) or hex (color="03b2f8") number
                embed = DiscordEmbed(title=f'D{value} was rolled...', description=f'[{result} new episodes, back to back! Click here to watch](<https://www.twitch.tv/memedhamsai>) !', color="FFFF00")

                # add embed object to webhook
                webhook.add_embed(embed)

                response = webhook.execute()
            except:
                 await ctx.send(f'Sorry, {ctx.author.name}, I\'m a dumb bot and I pooped myself.')
        else:
            await ctx.send(f'Sorry {ctx.author.name} is not in permit list.')

bot = Bot()
bot.run()
# bot.run() is blocking and will stop execution of any below code here until stopped or closed.