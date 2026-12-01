# Petra Examples

![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)

Welcome to the **petra-examples** repository! This project is a curated collection of programming examples written in **Petra**, a language designed to bring scalable formal methods to the masses.

This repository is designed as a sandbox for developers to learn, experiment, and formally verify Petra programs using a hybrid local/remote workflow.

**Official Documentation:** [www.petracode.co.uk](https://www.petracode.co.uk)

---

## 🚀 The Petra Workflow

Developing in Petra via this repository follows a unique two-step process:

1.  **Local Syntax Validation:** Use the **[petra-lsp](https://github.com/petracode-labs/petra-lsp)** project to check your code's syntax and constraints in real-time within your IDE.
2.  **Remote Formal Verification:** Raise a Pull Request (PR) to trigger the **Petra Verifier Build Server** on GitHub, which performs a full formal verification analysis.

> **Note for Fork Owners:** GitHub automatically disables workflow files on forks for security. You will see a "Workflows aren’t being run" banner, which is expected behavior and can be safely ignored.
>
> **Security Disclaimer:** The Petra Verifier strictly forbids modifications to workflow files. Furthermore, the verification engine operates in an isolated environment that does not execute your Java code or allow custom JUnit tests, ensuring the process cannot be used as a vector for data exfiltration or security breaches.

---

## 🛠️ Getting Started

### 1. Prerequisites
- **Java:** JDK 8 or higher.
- **Build Tool:** Apache Maven.

### 2. Local Syntax Validation
To validate your Petra code locally before pushing, set up and use the **[petra-stdlib](https://github.com/petracode-labs/petra-stdlib)** project in your IDE. 
This provides instant feedback on Petra Coord and Base syntax constraints directly in your editor as you type.

### 3. Add Petra Stdlib Maven Dependency
Add the following dependency to the `pom.xml` of your `petra-examples` project (or any Petra-based Java project).
See **[petra-stdlib](https://github.com/petracode-labs/petra-stdlib)**.

```xml
<dependency>
    <groupId>com.cognitionbox.petra.stdlib</groupId>
    <artifactId>petra-stdlib</artifactId>
    <version>0.0.24</version>
</dependency>
```

### 4. Remove Petra Verifier Maven Dependency
In order to successfully compile the project you will need to remove the following ```petra-verifier``` dependency, either by deleting or commenting out the current verifier dependency (do not commit this change):

```xml
<dependency>
   <groupId>com.cognitionbox.petra</groupId>
   <artifactId>petra-verifier</artifactId>
   <version>0.2.91-SNAPSHOT</version>
 </dependency>
```

---

## 📝 Rules of Engagement

To keep the build server happy and the verification process secure, please observe these strict constraints:

- **Java Files Only:** You may only commit and push changes to `.java` files. Modifying `pom.xml`, project configurations, or the `lib/` directory will result in an automatic build failure.
- **Testing:** Traditional unit tests can be written and used locally, but they should not be committed to the main branch, as the build server is only for executing Petra's formal verification process.
- **Rate Limits:** Users are currently limited to approximately **3 builds per hour**. Use your local syntax checker to catch early mistakes before pushing to GitHub!
- **Verification:** Formal verification is only triggered upon raising a **Pull Request**.

---

## 📚 Resources & Community

- **Learn Petra:** Head over to [www.petracode.co.uk](https://www.petracode.co.uk) for the full language specification and tutorials.
- **Contribute:** Found a bug or have a great example? See [CONTRIBUTING.md](CONTRIBUTING.md).

Enjoy democratized, scalable formal methods programming with Petra!

---

## 📄 License

This project is licensed under the **Apache License 2.0**. See the [LICENSE](LICENSE) file for details.
