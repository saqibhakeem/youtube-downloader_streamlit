
import os
import tempfile
import streamlit as st
import yt_dlp

st.title("YouTube Video Downloader")

url = st.text_input("Enter YouTube URL:")

if url:
    if st.button("Prepare Download"):
        with st.spinner("Downloading to server... Please wait."):
            # Create a temporary directory on the server
            with tempfile.TemporaryDirectory() as tmpdirname:
                # Setup options to save file into the temporary directory
                ydl_opts = {
                    "format": "best",  # Best pre-merged format (avoids FFmpeg errors on server)
                    "outtmpl": os.path.join(tmpdirname, "%(title)s.%(ext)s"),
                }

                try:
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        info = ydl.extract_info(url, download=True)
                        filename = ydl.prepare_filename(info)

                    # Read the downloaded file into memory
                    with open(filename, "rb") as f:
                        file_data = f.read()

                    # Provide the download button to the user's browser
                    st.success("Video ready!")
                    st.subheader("Preview")
                    st.video(file_data)
                    st.download_button(
                        label="Save Video to Your Device",
                        data=file_data,
                        file_name=os.path.basename(filename),
                        mime="video/mp4",
                    )
                except Exception as e:
                    st.error(f"An error occurred: {e}")
