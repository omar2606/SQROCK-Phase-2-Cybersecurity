# Web Server Operational Remediation Brief

## 1. Directory Discovery Risk

Directory discovery can identify accessible, restricted, or unintended web resources. Exposed administrative pages, configuration files, backups, and development endpoints can increase the attack surface.

**Defensive actions:**

* Remove unnecessary files and directories from production deployments.
* Do not deploy development, backup, or temporary files to production web roots.
* Regularly test deployed applications for unintended routes and resources.
* Treat HTTP `200`, `403`, and other responses as indicators requiring review.

## 2. Custom Routing Controls

Web applications should explicitly define which routes are available instead of relying on accidental file or directory exposure.

**Defensive actions:**

* Define application routes explicitly.
* Return `404 Not Found` for resources that do not exist.
* Restrict administrative routes using authentication and authorization.
* Disable automatic directory listing.
* Avoid exposing internal application paths through the web server.

## 3. File System Restrictions

The web server should have access only to the files required to serve the application.

**Defensive actions:**

* Use a dedicated application/web-server account.
* Apply least-privilege file and directory permissions.
* Make sensitive directories inaccessible to the web server.
* Use read-only access where write access is unnecessary.
* Separate application files from sensitive system files.

## 4. Access Control

A discovered route should not automatically provide access to sensitive functionality.

**Defensive actions:**

* Require authentication for administrative functionality.
* Apply authorization checks on every protected endpoint.
* Do not rely on hidden URLs as a security control.
* Restrict sensitive endpoints to authorized users or networks when appropriate.

## 5. Sensitive File Protection

Configuration files, credentials, source code, backups, and database dumps should never be directly accessible through the web server.

**Defensive actions:**

* Keep `.env`, credential files, source-control metadata, and database backups outside the web root.
* Block access to sensitive file extensions and directories where appropriate.
* Never store plaintext secrets in publicly served directories.
* Review production deployments for accidentally included files.

## 6. Logging and Monitoring

Web-server logs should provide enough information to identify repeated directory discovery and suspicious requests.

**Defensive actions:**

* Log requested paths, timestamps, client information, and HTTP status codes.
* Monitor repeated requests for nonexistent resources.
* Alert on unusual directory enumeration patterns.
* Retain logs according to organizational requirements.
* Regularly review logs for indicators of unauthorized discovery.

## 7. Deployment Recommendations

For production deployment:

1. Use explicit application routing.
2. Remove unnecessary files from the production image and web root.
3. Run the web server using a non-privileged account.
4. Apply least-privilege filesystem permissions.
5. Prevent direct access to sensitive files.
6. Disable unnecessary directory listing and services.
7. Protect administrative endpoints with authentication and authorization.
8. Continuously test the deployed application for unintended exposure.

## Conclusion

Directory discovery is useful for identifying resources that may unintentionally increase a web application's attack surface. The appropriate defensive response is not simply to hide discovered paths, but to minimize exposed resources, enforce explicit routing and access controls, and restrict the web server's filesystem permissions according to least-privilege principles.
