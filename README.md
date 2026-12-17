# olivieri.me Projects

Source for the tools and experiments at https://olivieri.me/side-projects/.

Everything in `site/` is deployed to `public_html/Projects/` on the web server
(so `site/LineworkChartBuilder.html` is served at
https://olivieri.me/Projects/LineworkChartBuilder.html).

## Updating the live site

1. Commit and push changes to `main`.
2. In cPanel, open **Git Version Control**, choose **Manage** on this repository,
   then on the **Pull or Deploy** tab click **Update from Remote** and then
   **Deploy HEAD Commit**.

Deploying copies files in; it never deletes anything already on the server.
To remove a project, delete it from the repo and from the server's
`public_html/Projects` folder.
