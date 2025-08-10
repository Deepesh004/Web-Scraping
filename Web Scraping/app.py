import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd
from io import BytesIO

def main():
    st.title("Web Scraping App with BeautifulSoup")

    # User input for URL
    url = st.text_input("Enter URL to scrape:", "")

    # User input for custom BeautifulSoup command
    custom_command = st.text_input("Enter custom BeautifulSoup command (e.g., soup.find('div')):", "")

    # Button to trigger scraping
    if st.button("Scrape"):
        if url:
            try:
                # Send a GET request to the URL
                response = requests.get(url)
                soup = BeautifulSoup(response.content, 'html.parser')

                # Data dictionary to hold the scraped information
                data = {}

                # Display and collect page title
                st.subheader("Page Title")
                page_title = soup.title.string if soup.title else "No title found"
                st.write(page_title)
                data['Page Title'] = [page_title]

                # Display and collect the name of the title tag
                st.subheader("Title Tag Name")
                title_tag_name = soup.title.name if soup.title else "No title tag found"
                st.write(title_tag_name)
                data['Title Tag Name'] = [title_tag_name]

                # Display and collect the parent of the title tag
                st.subheader("Title Tag Parent Name")
                title_parent_name = soup.title.parent.name if soup.title and soup.title.parent else "No title parent found"
                st.write(title_parent_name)
                data['Title Tag Parent Name'] = [title_parent_name]

                # Display and collect the first paragraph
                st.subheader("First Paragraph")
                first_paragraph = soup.p
                first_paragraph_text = first_paragraph.get_text() if first_paragraph else "No paragraph found"
                st.write(first_paragraph_text)
                data['First Paragraph'] = [first_paragraph_text]

                # Display and collect the class of the first paragraph
                st.subheader("Class of First Paragraph")
                first_paragraph_class = soup.p['class'] if soup.p and 'class' in soup.p.attrs else "No class attribute found"
                st.write(first_paragraph_class)
                data['First Paragraph Class'] = [first_paragraph_class]

                # Display and collect the first anchor tag
                st.subheader("First Anchor Tag")
                first_anchor = soup.a
                first_anchor_text = first_anchor.get_text() if first_anchor else "No anchor tag found"
                st.write(first_anchor_text)
                data['First Anchor Tag'] = [first_anchor_text]

                # Display and collect all anchor tags
                st.subheader("All Anchor Tags")
                all_anchors = soup.find_all('a')
                all_anchors_text = [anchor.get_text() for anchor in all_anchors] if all_anchors else ["No anchor tags found"]
                for anchor in all_anchors_text:
                    st.write(anchor)
                data['All Anchor Tags'] = all_anchors_text

                # Display and collect element by ID
                st.subheader("Element by ID ('link3')")
                element_by_id = soup.find(id="link3")
                element_by_id_text = element_by_id.get_text() if element_by_id else "No element with ID 'link3' found"
                st.write(element_by_id_text)
                data['Element by ID'] = [element_by_id_text]

                # Execute and collect custom BeautifulSoup command
                if custom_command:
                    st.subheader("Custom BeautifulSoup Command Result")
                    try:
                        custom_result = eval(custom_command)
                        custom_result_text = custom_result.get_text() if custom_result else "No result from custom command"
                        st.write(custom_result_text)
                        data['Custom Command Result'] = [custom_result_text]
                    except Exception as e:
                        st.write(f"Error executing custom command: {e}")
                        data['Custom Command Result'] = [f"Error: {e}"]

                # Convert collected data to DataFrame
                df = pd.DataFrame.from_dict(data, orient='index').transpose()

                # Convert DataFrame to Excel
                output = BytesIO()
                with pd.ExcelWriter(output, engine='openpyxl') as writer:
                    df.to_excel(writer, index=False)
                output.seek(0)

                # Provide download link for Excel file
                st.download_button(
                    label="Download data as Excel",
                    data=output,
                    file_name="scraped_data.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

            except requests.exceptions.RequestException as e:
                st.write("Error: Failed to retrieve content from URL")
                st.write(e)
            except Exception as e:
                st.write("An error occurred during scraping:")
                st.write(e)

if __name__ == '__main__':
    main()
