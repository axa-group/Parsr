/**
 * Copyright 2020 AXA Group Operations S.A.
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

import { expect } from 'chai';
import * as fs from 'fs';
import 'mocha';
import * as os from 'os';
import * as path from 'path';
import { Document } from '../server/src/types/DocumentRepresentation';
import { OcrExtractorFactory } from '../server/src/input/OcrExtractor';

class StubOcrExtractor extends OcrExtractorFactory {
  public async scanFile(): Promise<Document> {
    return new Document([]);
  }
}

describe('OcrExtractorFactory.isPdfFile', () => {
  const extractor = new StubOcrExtractor(null);
  let tmpDir: string;
  let pdfFile: string;
  let txtFile: string;

  before(() => {
    tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'parsr-filetype-'));
    pdfFile = path.join(tmpDir, 'sample.pdf');
    txtFile = path.join(tmpDir, 'sample.txt');
    fs.writeFileSync(pdfFile, Buffer.from('%PDF-1.4\n%EOF\n'));
    fs.writeFileSync(txtFile, Buffer.from('plain text content'));
  });

  after(() => {
    fs.unlinkSync(pdfFile);
    fs.unlinkSync(txtFile);
    fs.rmdirSync(tmpDir);
  });

  it('returns true for a PDF file', async () => {
    expect(await extractor.isPdfFile(pdfFile)).to.equal(true);
  });

  it('returns false for a non-PDF file', async () => {
    expect(await extractor.isPdfFile(txtFile)).to.equal(false);
  });
});
