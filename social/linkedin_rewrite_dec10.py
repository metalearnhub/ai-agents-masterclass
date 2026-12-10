"""Rewrite queued LinkedIn posts (p18-p29) into rotating formats (Dijae, Dec 10 2026).
Same voice and facts, different structure, tone and ending. Writes into cvl content bank posts.json."""
import json, re, sys
P = '/home/claude/cvl/crm/content-bank/posts.json'

NEW = {
'p18': ('Mini case', "The agent wasn't the problem. The missing document was.", """The agent wasn't the problem. The missing document was.

Imagine a small clinic that sets up an AI agent to handle booking changes. In the demo it looks perfect. In week one it gives three different answers to the same question.

Nobody had written down how rescheduling actually works. The steps lived in the head of one front-desk person, so the agent guessed. Differently every time.

The fix took an afternoon, not a new tool. She wrote the steps the way she really does them, marked the two points that need a manager's approval, and that page became the agent's instructions.

It also became the test: did the agent follow the steps?

Write the SOP before you write the prompt.

(Illustrative example.)

#AIAgents #SOP #ProcessImprovement"""),

'p19': ('The one question', "Who answers the questions nobody else can?", """One question tells you whether your AI agent will be any good:

Who on your team answers the questions nobody else can?

That person holds what your agent is missing. Your prices and policies are written somewhere. The exceptions usually aren't.

An agent doesn't learn those from a better model. It learns them from your people: the real questions customers ask, the best answers your most experienced staff give, each fact kept in one place, and a monthly review by the same experts.

Your agent gets better when your team teaches it.

So, who is that person in your business? Start with them.

#AIAgents #KnowledgeManagement #CustomerService"""),

'p20': ('Contrarian take', "Your first AI project should be boring.", """Your first AI project should be boring.

Not the impressive demo. Not the one that replaces a whole role. The dull, frequent task nobody enjoys.

Boring is where automation pays back fastest and fails least. A task that happens many times a week, follows the same steps, runs on clear rules and is easy to check when something goes wrong is a task an agent can learn without surprises.

The complex, high-stakes work isn't off the table. It just goes second, after the simple wins prove the system works and your team trusts it.

Exciting first projects make good presentations. Boring first projects make it to month six.

#Automation #AIAgents #Productivity"""),

'p21': ('Before / After', "Same chatbot. Very different December.", """Same chatbot. Very different December.

Before the rush:
Holiday hours still say "open daily." The delivery cut-off isn't in the bot. Nobody tested a returns question since summer. When the bot gets stuck, the chat just sits there.

After a one-hour prep:
Hours, cut-offs and promos updated. The questions that spike in peak season (shipping, stock, returns) tested on purpose. One named person takes over when the bot can't answer. Conversations reviewed every day, and anything broken fixed the same day.

A chatbot that coped in a quiet month can still fail on the busiest day of the year. Peak season is the real test, so run it before your customers do.

#Chatbots #Ecommerce #CustomerService"""),

'p22': ('Myth vs Reality', "The fastest AI quote is rarely the best one.", """Three things owners believe about hiring an AI builder:

Myth: The fastest quote means the most experienced builder.
Reality: Fast quotes often skip the questions that decide whether the project works.

Myth: A good builder already knows what you need.
Reality: A good builder asks: what's the one job, and what number proves it works?

Myth: Testing happens at the end.
Reality: The test plan is agreed before the build, along with what the agent must never do and when it hands off.

If nobody asks where your facts live and who keeps them current, those answers get decided during the build. Usually by accident.

Hire the builder who asks the most questions.

#AIAgents #Outsourcing #BusinessStrategy"""),

'p23': ('Numbered playbook', "Before you add more AI next year, review what you already run.", """Before you add more AI next year, review what you already run.

Automations pile up quietly. A chatbot here, a follow-up flow there, an integration someone set up and forgot.

A 4-step year-end review:

1. List every bot, flow and integration you run
2. Check whether each one still moves the number it was built for
3. Check the facts it uses: prices, policies, hours
4. Decide one by one: keep, fix or retire

The best 2027 plan might start by switching something off.

Save this for your last week of the year.

#Automation #AIAgents #Planning"""),

'p24': ('Dialogue', "Should I hire a VA or set up a chatbot?", """"Should I hire a VA or set up a chatbot?"

I'd answer that one with a question: which work are you trying to cover?

"The same questions all day. Prices, hours, booking."
That's chatbot work. Instant, every hour of the day.

"And the customer who's upset about a late order?"
That's VA work. Judgment, exceptions, relationships.

"So both?"
Usually, yes. With clear hand-off rules between them and one inbox where both can see the full conversation.

The chatbot takes the repetitive load. The VA's hours go to the work that actually needs a person.

The useful question isn't "which one." It's "who does what."

#VirtualAssistant #Chatbots #SmallBusiness"""),

'p25': ('Before / After', "Customers don't hate AI. They hate being trapped by it.", """Customers don't hate AI. They hate being trapped by it.

What trapped looks like:
A customer asks about a refund. The bot answers with the returns policy. They ask again. Same answer. There's no way to reach a person, so they leave and post about it.

What a clear line looks like:
The AI answers the simple things alone: hours, prices, order status, booking. For quotes and special requests, it drafts and a person approves. Complaints, refunds and sensitive cases go straight to a person. And anyone can ask for a human at any point.

Automate the answer. Keep the relationship human.

#CustomerService #AIAgents #CustomerExperience"""),

'p26': ('Contrarian take', "A leaderboard won't tell you which AI model to use.", """A leaderboard won't tell you which AI model to use.

Benchmarks rank models on standard tests: the same questions, scored the same way, for every model. That's useful. It's also not your business.

No benchmark asks about your prices, your return policy or the way your customers phrase things. A model can top the chart and still fumble your most common question.

Use benchmarks for a shortlist, nothing more. Then build your own small test: real questions from your conversations, with the correct answers written down. Run each shortlisted model on it and decide from that.

A benchmark score is not a job interview. Your own test set is.

#AIModels #AIAgents #TechStrategy"""),

'p27': ('The one question', "What happens to my bill in my busiest month?", """Before you sign with any AI vendor, ask one question:

"What happens to my bill in my busiest month?"

The answer tells you which pricing model you're really on.

Per seat: the bill stays flat, but you pay whether the tool is used or not.
Per conversation: it scales with volume, so the busy months cost more.
Per outcome: you pay for results, so "result" needs a clear definition in writing.

None of these is always best. A small, steady inbox suits one. A seasonal business with spikes suits another.

How you pay for an AI agent shapes what you get from it. Ask the question before the invoice answers it for you.

#AIPricing #AIAgents #CostControl"""),

'p28': ('Mini case', "The automation worked perfectly, until the person who built it went on leave.", """The automation worked perfectly, until the person who built it went on leave.

Imagine a small online shop. Orders flow from the website into the inventory sheet and a confirmation goes out automatically. It runs for months without anyone thinking about it.

Then one app changes a field name. Orders stop syncing. Nobody gets an alert, nobody else knows how it was set up, and it takes a week of customer complaints to notice.

The tool wasn't the problem. Zapier, Make, n8n and others can all connect your apps. The questions that matter come later: who maintains it, what it costs in your busiest month, and whether you can see what ran and get alerted when it fails.

An automation nobody can fix is a liability, not an asset.

(Illustrative example.)

#Automation #NoCode #Operations"""),

'p29': ('Myth vs Reality', "An AI policy doesn't need 30 pages.", """Your team may already be using AI tools at work. Three myths that stop owners from writing the rules down:

Myth: An AI policy has to be a long legal document.
Reality: One page covers what matters.

Myth: Rules will slow people down.
Reality: Clear rules let people use AI with confidence instead of guessing.

Myth: Everyone already knows what not to share.
Reality: Write it anyway: no customer details, passwords or private documents in AI tools.

The page needs four lines: which tools are approved, what data never goes in, what a person must review before it's sent, and who to ask when something isn't clear.

Does your business have that page yet?

#AIPolicy #AIGovernance #SmallBusiness"""),
}

BANNED = re.compile(r'micro ?1|ai labs|rubric|referral|contract|annotation|rlhf|ai trainer|in my work|in my role|working in the role', re.I)
d = json.load(open(P))
for x in d['posts']:
    if x['id'] in NEW:
        fmt, title, text = NEW[x['id']]
        assert len(text) <= 1300, (x['id'], len(text))
        assert not BANNED.search(text), x['id']
        assert text.count('#') == 3, x['id']
        x['post'] = text
        x['title'] = title
        x['format'] = fmt
        print(x['id'], x['date'], fmt, len(text))
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
