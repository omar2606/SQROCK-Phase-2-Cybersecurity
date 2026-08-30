# Secure Production Docker Container Checklist

## 1. Base Image Security
- [ ] Use a trusted, minimal base image.
- [ ] Avoid `:latest`; pin a specific version.
- [ ] Prefer immutable image digests for production.
- [ ] Regularly scan base images for vulnerabilities.
## 2. Multi-Stage Builds
- [ ] Use separate build and runtime stages.
- [ ] Keep compilers and development tools out of the final image.
- [ ] Copy only required application artifacts into the runtime stage.
- [ ] Keep the production image as small as practical.
## 3. Non-Privileged Runtime
- [ ] Create/use a dedicated non-root user.
- [ ] Add an explicit `USER` instruction.
- [ ] Avoid running the application as `root`.
- [ ] Give the runtime user only the permissions it requires.
## 4. Network Exposure
- [ ] Expose only ports required by the application.
- [ ] Do not expose SSH unless explicitly required.
- [ ] Avoid unnecessary network services.
## 5. Secrets & Configuration
- [ ] Never hard-code passwords, API keys, or tokens.
- [ ] Use environment variables or a secrets manager.
- [ ] Do not copy secret files into the image.
## 6. Package & Dependency Security
- [ ] Install only required packages.
- [ ] Remove unnecessary build dependencies from the runtime image.
- [ ] Keep application dependencies updated.
- [ ] Scan the final image for known vulnerabilities.
## 7. Runtime Hardening
- [ ] Use a read-only filesystem where practical.
- [ ] Drop unnecessary Linux capabilities.
- [ ] Avoid privileged containers.
- [ ] Apply resource limits where appropriate.
## 8. Image Reproducibility
- [ ] Pin base-image versions.
- [ ] Pin important dependencies.
- [ ] Use immutable image digests for critical production deployments.
- [ ] Rebuild images through a controlled CI/CD process.