/* Self-contained CSV reading exercise. No storage, analytics or network calls. */
(() => {
  if (customElements.get('fg-csv-lab')) return
  const cases = [
    ['tag,site,count\n007,"Bay, East",4', 'How many fields are in the observation?', ['Two','Three','Four'], 1,
     'The quotes keep Bay, East together. The other fields are 007 and 4.'],
    ['tag,note\n007,"calm\nthen rain"\n008,sunny', 'How many observations follow the header?', ['Two','Three','Four'], 0,
     'The line break belongs to the note for 007. Only 008 starts another observation.'],
    ['tag,note\n007,"Sign reads ""Closed"""', 'What text belongs in the note?', ['Sign reads Closed','Sign reads ""Closed""','Sign reads "Closed"'], 2,
     'Inside a quoted field each doubled quote becomes one literal quote. The outer quotes mark the field boundaries.'],
    ['tag,count,note\n007,0,\n008,,fog', 'Which tag has no count recorded?', ['007','008','Both'], 1,
     '007 has a recorded zero. For 008 there is nothing between the two commas. Check the data dictionary before deciding what an empty value means.']
  ]
  class CsvLab extends HTMLElement {
    connectedCallback() {
      if (this.ready) return
      this.ready = true
      const make = (tag, text) => {
        const el = document.createElement(tag)
        el.textContent = text
        return el
      }
      const progress = make('p','')
      const code = make('pre','')
      const group = make('fieldset','')
      const prompt = make('legend','')
      prompt.tabIndex = -1
      const feedback = make('p','')
      feedback.setAttribute('role','status')
      const next = make('button','')
      next.type = 'button'
      this.replaceChildren(progress,code,group,feedback,next)
      let index = 0, score = 0
      const show = () => {
        const [sample,question,options,key,reason] = cases[index]
        progress.textContent = 'Field notes  /  '+(index+1)+' of '+cases.length
        code.textContent = sample
        prompt.textContent = question
        group.replaceChildren(prompt)
        feedback.textContent = ''
        next.hidden = true
        for (const [i,label] of options.entries()) {
          const choice = make('button',label)
          choice.type = 'button'
          choice.onclick = () => {
            if (!next.hidden) return
            if (i===key) score++
            for (const option of group.querySelectorAll('button')) option.setAttribute('aria-disabled','true')
            choice.dataset.chosen = 'yes'
            const last = index===cases.length-1
            feedback.textContent = (i===key?'Correct. ':'Answer — '+options[key]+'. ')+reason+
              (last?' You got '+score+' of '+cases.length+' correct.':'')
            next.textContent = last?'Try again':'Next question →'
            next.hidden = false
          }
          group.append(choice)
        }
      }
      next.onclick = () => {
        if (++index===cases.length) { index=0; score=0 }
        show()
        prompt.focus()
      }
      show()
    }
  }
  customElements.define('fg-csv-lab',CsvLab)
})()
