# Juggler User Guide

Log in to Juggler as a normal user at [http://localhost:8000](http://localhost:8000) (for local development) or [https://saas.example.com](https://saas.example.com) (for production); you'll be offered a list of secondary web-apps that you can run.

When you select a web-app for the first time, Juggler starts showing a spinner and does some preparation in the background.

After a while, the spinner disappears and your browser changes location to [http://localhost:8000/47edfce2-e838-46cd-8bbf-81a01e49457c](http://localhost:8000/47edfce2-e838-46cd-8bbf-81a01e49457c) (example address), where you can use your own reserved instance of the chosen web-app.

If the secondary web-app allows it, you can also freely share links to your instance with your colleagues.

If you go back to the Juggler homepage at [http://localhost:8000](http://localhost:8000), you can see the list of live web-app instances you have. Upon clicking on one of them, for example the one you started before, you'll be brough to the same address and see again your reserved instance. 

Each user can deploy several web-apps and even multiple instances of the same web-app; the list of app instances associated with each user is saved in the Instances model. 

Reserved instances are alive for a predefined amount of time. If you try to open a reserved instance after that, the link will return "502 Bad Gateway". Luckily you can start from scratch again and spin a new one!
