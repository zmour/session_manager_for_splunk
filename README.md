# Session Manager for Splunk

**Download:** [session-manager-for-splunk_110.tgz](https://github.com/zmour/session_manager_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

Admins can see who is connected, from how many places, and end every session of a user at once (after a password change, a departure or a suspected takeover). Every user sees their own last logins. Session keys never leave the server: the command looks them up and ends them itself.

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.

Listing and ending sessions requires the `admin_all_objects` capability.

## Pages
- **Overview**: sessions and logins
- **End sessions**: end all sessions of a user
- **My logins**: your own history
- **Guide**: how to use

## How to use it
1. Check *Overview* for users with many sessions or failed logins.
2. On *End sessions*, type the user, preview, then apply with dry run off.
3. Users open *My logins* to check their own access.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D hero panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## Release notes

### 1.1.0
- Fixed: searches that filtered after a macro ending in a calculation were invalid and returned an error.
- New: tab bar with icons on every page.
- New: 3D flow map with stacked layers, icons, animated flows and incident badges (replaces the rotating graph).
- New icons.

## License

Apache-2.0. Bundled libraries keep their own license.
