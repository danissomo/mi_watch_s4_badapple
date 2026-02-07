import file from '@system.file';

export function extractOneFrame(binFilePath, outputDir, meta, notify, index, logger){
  return new Promise((resolve, reject) => {
    const { offset, length } =  meta.frames[index];
    file.readArrayBuffer({
      uri: binFilePath,
      position: offset,
      length: length,
      
      success: (res)=> {
        const outUri = `${outputDir}/${index % 100}.jpg`;
        file.writeArrayBuffer({
          uri: outUri,
          buffer: res.buffer,
          append: false,
          success: () => {
            logger(`${offset}, ${index}` )
            notify(index, outUri, meta);
            resolve(1)
            res = null
          },
          fail: (err) => {
            logger(`Write error frame ${index} ${err}`)
            reject(err)
          }
        });
      },
      fail: (err) => {
        logger(`Read error frame ${index} ${err}`)
        reject(err)
      }
    });
  })
}


export async function render_frames(binFilePath, outputDir, meta, notify, logger) {
  const start_time = Date.now()
  let last_index = 0;
  let stop  = false
  let compute_func = async () => {
    if (stop) return
    const cur_frame = Math.round(((Date.now() - start_time)*meta['fps']/1000.0) % meta['count'])
    if (last_index != cur_frame) {
      try {
        extractOneFrame(binFilePath, outputDir, meta, notify, cur_frame, logger)
      } catch (error) {
        console.log(error)
      }
    }
    last_index = cur_frame
    setTimeout(compute_func, 800.0/meta['fps'])
  }
  compute_func()
  return () => {stop = true}
}