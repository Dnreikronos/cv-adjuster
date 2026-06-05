Hi Doug,

Thanks for the detailed note, and honestly, thanks for being clear about what this role really is. I'd rather answer these as someone who's upfront about where he's strong and where he'd be learning than pretend the gaps aren't there. So here's my honest thinking on each one.

1. Upload, processing, transcoding, storage, and delivery at millions of uploads/day

Sure, let me walk through how I'd build it end to end.

I'd keep the video bytes off the application servers completely. The client asks the API for a presigned upload URL and uploads straight into object storage, so the app server only hands out the URL and writes a metadata row. I'd make the uploads resumable and chunked, because mobile networks in the markets you're going after tend to drop connections halfway through, and you really don't want a half-uploaded 40-second clip starting over from zero. I'd also put ingest buckets in a few regions so the upload hop stays short, then pull everything back to a primary.

Once an upload finishes, storage fires an event onto a queue and that kicks off processing. A worker pool picks up jobs and, for each video, probes the file, transcodes it into an adaptive bitrate ladder (a handful of renditions, roughly 360p up to 1080p), packages it to HLS/CMAF in short 2 to 4 second segments, grabs a poster thumbnail and a scrub preview, normalizes the audio, and runs moderation plus whatever AI translation or caption hooks you want in the path. Short clips transcode fast and the work is embarrassingly parallel, so the way you handle volume is horizontal scale: autoscale the worker fleet on queue depth, lean on hardware encoders to keep the cost down, and run most of it on spot capacity since the jobs are safe to retry.

That retryable part is the piece I've actually built. Every job is idempotent, with a per-video state machine (uploaded, processing, ready, failed) and a dead-letter queue for the ones that keep failing. I hardened Kafka consumers to 99.99% idempotency on a pipeline doing 140M+ transactions a month, so building a transcode pipeline that can crash, replay, and never double-process or lose a video is honestly the kind of work I already do.

For storage I'd tier by reality: most uploads barely get viewed, so the master file ages down to cold storage after transcode (I'd keep it around in case we re-encode for a new codec later) while the live renditions stay hot. Delivery sits behind a CDN serving the segments, with an origin shield so the object store doesn't get hammered on a cache miss, signed URLs for access control, and more than one CDN for global reach and failover. I'll be straight with you: the CDN tuning and the encoding-ladder economics are the parts I haven't run in production, and that's exactly what question 3 is about.

2. A TikTok-style feed with low startup latency and smooth playback worldwide

There are really two problems hiding in this one: picking what to play (ranking) and getting the bytes on screen fast (delivery). Ranking is its own recommendation system, so I'll focus on the infrastructure side, which is making whatever the ranker hands you start instantly and never stutter.

Most of that "instant" feel comes down to prefetching. The feed is a vertical queue, so while someone watches clip N, the client already has the manifest and first segment of N+1 and N+2 sitting in memory. On top of that I'd start playback at a low rendition so the first segment is tiny and decodes right away, keep segments and GOP short so there's always a nearby keyframe to start on, and show the poster frame the second the row scrolls into view so it never looks blank while the first segment loads. The manifest and that first segment come from the edge POP closest to the user.

Smooth playback is mostly adaptive bitrate doing its job: when bandwidth drops, the player steps down a rung instead of stalling, and rebuffer ratio becomes the number I'd actually watch. The other half is cache hit ratio. Short-form viewing is very head-heavy, where a small set of viral clips pulls most of the views, so I'd push those hot to every POP instead of waiting for the first user in each region to take a cache miss. The long tail comes from a regional cache through the origin shield. The feed service itself can run regionally with the candidate list cached in Redis, which I've used on hot paths plenty, while the heavy bytes always come from the CDN and never the app tier. And for people on weak mobile networks, I'd start conservative on the rendition and adapt up quickly rather than the other way around.

3. Closing the transcoding and CDN gap, and where the real learning is

Here I'll be honest: the systems layer carries over directly, and the video-specific layer is new for me.

What carries over is most of the pipeline I just described. Event-driven jobs, idempotent retryable workers, queue-driven autoscaling, object storage, state machines, observability. A transcoding pipeline is basically a distributed job system with ffmpeg sitting in the middle, and the distributed job system part is what I do every day.

What I'd genuinely have to learn is the encoding side: codec tradeoffs and economics (H.264 vs H.265 vs AV1, quality against cost against device support, ladder design, per-title encoding). At millions of clips a day, the encode bill and the quality you ship get decided right here, and I don't have production scar tissue on it yet. After that, ffmpeg under real load and how it behaves on broken or corrupt uploads, and the CDN and player side: cache strategy, multi-CDN, origin shielding, signed URLs, and the player buffering logic that really sets startup time and rebuffer ratio.

I've actually been reading into this already. I studied how teams like Mux, Cloudflare Stream, and Netflix write about it on their engineering blogs, and the Demuxed talks are a goldmine for the encoding and quality-of-experience side. The way I'd close the gap for real is to build a small end-to-end prototype first (ffmpeg into an HLS ladder, into a CDN, into an instrumented player), wire up startup time and rebuffer ratio as real metrics, and then push volume and watch where it breaks. I'd much rather lean on the open-source stacks those teams have shared than reinvent any of it.

The reason I'm not bluffing about how fast I can ramp is that my open-source record is exactly this move. I keep dropping into big unfamiliar codebases and shipping real fixes: a macOS deadlock in Zed's GPUI renderer, an internal compiler error in the Sway compiler, diagnostics work in rustc. None of those were my domain the week before I opened the PR. Video would be the same pattern, just with a much clearer commercial target. I believe the hardest part, and the one I'd go after first, is the encoding economics and quality tuning at scale, since that only really shows up under live traffic and real cost pressure.

4. Owning the architecture of a major subsystem and leading engineers

Sure. I've owned subsystems end to end and I've led engineers, but I want to be precise about the scope instead of inflating it.

On ownership: at Docile I designed and built a Golang platform that the Commercial and Marketing teams used to run promotional campaigns, from the data model all the way to deployment, and it was mine to own. I also built the fiscal-document (NF-e) validation system on MongoDB and owned the database and indexing strategy, which cut query times by up to 85%. At RD Saúde I led the Oracle to PostgreSQL migration of the invoicing layer, rewriting execution plans, redesigning indexes, and making the data-model calls. Those were long-term design decisions I owned, not tickets I picked off a board.

On leading people: I mentored 5 engineers on Go concurrency and architecture, and team velocity went up around 30% the next quarter. I onboard new hires on architecture and database design, and outside my salaried work I mentor 60+ engineers on smart contracts and blockchain architecture.

Here's the honest boundary, though. I've owned the direction of specific systems and I've helped engineers grow, but I haven't held a formal title running a standing team that owns one large subsystem over several years. Owning OleOle's video platform and leading the engineers on it would be a real step up in scope for me. I believe I'm ready for that step, and I'd rather tell you that straight than pretend I've already done it.

5. Startup mindset

Fair premise: my salaried roles have been at established companies. But honestly, the way I actually build looks a lot more like a startup than those logos suggest.

I'm constantly building things from zero to one on my own. Most of my projects are solo, from an empty repo through the backend, the smart contracts, the frontend, and the deploy: a ZK dark-pool DEX, a Solana compliance layer, a payment gateway, a live streaming-donation platform. That's the "nobody is handing you a spec" muscle. Hackathons are pretty much my default weekend, and that's the startup environment in miniature: fixed time, no resources, requirements you figure out as you go, and something that has to work by the deadline. I keep choosing them on purpose. In a normal week I'm already jumping across Go, Rust, Solidity, Postgres, frontend, DevOps, and AI integration, so wearing a few hats at once is just my current normal, not a stretch. Even inside the big company I was on the new stuff, helping ship RD Saúde's first AI feature, a RAG system, from nothing.

What really pulls me toward OleOle is being early enough to make the architecture decisions instead of inheriting them, on a product I'd genuinely use. I follow football, so this one isn't abstract for me at all.

My profiles, so you can look over the recent work:
GitHub: github.com/Dnreikronos
LinkedIn: linkedin.com/in/blsoaresdev

Happy to go a lot deeper on any of these, especially the video pipeline, on a call whenever works for you.

Best,
João


(Optional add-on below, only paste this in if you want to raise compensation in the same reply.)

Thanks for being upfront that the deferred period accrues rather than being unpaid work, I appreciate that. Before I commit, I'd love to get a few specifics in writing so we're on the same page:

How long do you expect the deferred period to run? A couple of months and most of a year are pretty different bets for me.

What monthly figure am I accruing, and is that close to market rate or more of a nominal amount?

Is the accrual captured in a signed agreement rather than just an email? An informal IOU is hard to lean on when we sit in different countries.

If funding slips or doesn't close, what happens to the accrued amount? Does it convert to equity, get forgiven, or stay a real payable the company owes me?

Roughly what does the post-funding package look like, meaning salary band, equity percentage, and token allocation? That's the upside I'd be taking the risk for.

I'm genuinely interested in the problem and the stage. I just want the terms written down clearly before I start.
