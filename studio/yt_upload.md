# Putting a Short on YouTube
Channel @alphaapkstore, Composio toolkit `youtube`, account `youtube_lenny-cannon` (channel id UCIHQ2QvEpCzIunTJrbhZJcA).

**The daily limit.** Uploads go through a limit that all Composio users share. It is often used up later in the day and starts again at midnight in California: 13:30 India time in winter, 12:30 in summer. So upload soon after that. "Quota exceeded" or 403 `quotaExceeded` before that time is normal: wait for the reset, do not try again and again.

1. Put the finished videos on the `youtube` branch: `python3 yt_push.py y004-name y005-name` (from `studio`, videos in `out/`).
2. In the Composio remote workbench, for each video (keep a cell under 3 minutes, one video per cell):
```python
import urllib.request,json
ID='y004-name'; f=f'/mnt/files/{ID}.mp4'
urllib.request.urlretrieve(f'https://raw.githubusercontent.com/brarr7734-sudo/alphaff-reels/youtube/{ID}.mp4',f)
up,err=upload_local_file(f)
r,e=run_composio_tool('YOUTUBE_MULTIPART_UPLOAD_VIDEO',dict(title=TITLE,description=DESCRIPTION,categoryId='23',privacyStatus='private',tags=TAGS,videoFile=dict(name=ID+'.mp4',mimetype='video/mp4',s3key=up['s3key'])),account='youtube_lenny-cannon')
print(json.dumps(r)[:600],str(e)[:300])
```
3. Set the time it goes public (UTC: 18:00 India time is 12:30Z, 06:00 India time is 00:30Z) and "not made for kids":
```python
r,e=proxy_execute('PUT','https://www.googleapis.com/youtube/v3/videos',toolkit='youtube',query_params={'part':'status'},body={'id':VIDEO_ID,'status':{'privacyStatus':'private','publishAt':'2026-12-27T12:30:00Z','selfDeclaredMadeForKids':False}})
```
4. Check with YOUTUBE_GET_VIDEO_DETAILS_BATCH (parts snippet, status, processingDetails) that the time is right. Write the video id and time in `yt_log.json`.

Before uploading look at `yt_log.json` and at the latest videos of the channel. Never upload the same story twice.
