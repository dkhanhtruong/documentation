# LaTeX Documents Collection

A collection of all summarize documents, notes written in LaTeX.

## Requirements

Choose **one** of the two options below:

### Option A: Build locally

- Windows 10/11
- [TeX Live](https://www.tug.org/texlive/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop) extension

### Option B: Build online

- A free [Overleaf](https://www.overleaf.com/) account

## Setup

### Option A: Build locally with TeX Live

#### 1. Install TeX Live

Download the installer from [the TeX Live website](https://www.tug.org/texlive/acquire-netinstall.html) and run `install-tl-windows.exe`. The full installation is large (several GB) and may take a while to finish.

#### 2. Add TeX Live to your PATH

The installer usually does this automatically. If not:

1. Open **Edit the system environment variables**.
2. Click **Environment Variables**.
3. Choose either **User variables** or **System variables** (your choice).
4. Select the **Path** variable and click **Edit**.
5. Click **New** and enter (replace `2026` with your installed version):

   ```text
   C:\texlive\2026\bin\windows
   ```

6. Click **OK** to save, then restart your terminal and VS Code.

Verify the installation:

```bash
pdflatex --version
latexmk --version
```

#### 3. Open the project in VS Code

1. Clone this repository.
2. Open VS Code, go to **File > Open Folder**, and select the cloned project folder.
3. Install the **LaTeX Workshop** extension from the Extensions tab.

#### 4. Build the PDF

You can build in either of two ways:

- **Using VS Code:** open the `.tex` file you want to compile, then press `Ctrl + Alt + B`. The PDF can be previewed with `Ctrl + Alt + V`.
- **Using the terminal:** from the project folder, run:

  ```bash
  latexmk -pdf main.tex
  ```

The generated `main.pdf` will appear in the same folder as the `.tex` file.

> If your documents contain Vietnamese text, use XeLaTeX or LuaLaTeX instead:
>
> ```bash
> latexmk -xelatex main.tex
> ```

To remove temporary build files:

```bash
latexmk -c
```

### Option B: Build online with Overleaf

#### 1. Prepare the project

1. Clone this repository, or download it as a ZIP file (**Code > Download ZIP**).
2. If you downloaded the ZIP, keep it as is. Overleaf can read ZIP files directly.

#### 2. Import into Overleaf

1. Log in to [Overleaf](https://www.overleaf.com/).
2. Click **New Project > Upload Project**.
3. Select the ZIP file and wait for the upload to finish.

#### 3. Configure the compiler

1. Open the project and click the **Menu** button at the top left.
2. Under **Settings**, set **Compiler** to `pdfLaTeX`, `XeLaTeX`, or `LuaLaTeX` depending on the document (use `XeLaTeX` or `LuaLaTeX` for Vietnamese).
3. Set **Main document** to the `.tex` file you want to compile.

#### 4. Build and download the PDF

1. Click **Recompile** to generate the PDF.
2. Click the **Download PDF** icon to save the file.

## Usage

- **Local:** open the `.tex` file you want to compile, press `Ctrl + Alt + B` to build, then open the generated `.pdf` file.
- **Overleaf:** select the main document, click **Recompile**, then download the PDF.
